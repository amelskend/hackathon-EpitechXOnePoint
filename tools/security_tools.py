"""Outils déterministes de l'axe sécurité : version minimale en Python pur.

Détecte, sans exécuter le dépôt (constitution, article 5) :
- secrets commités (motifs de core/masking.py)               -> CWE-798
- fichiers .env versionnés                                   -> CWE-798 (ou CWE-16 sans secret)
- CORS ouvert à toutes les origines                          -> CWE-942
- mode debug activé                                          -> CWE-16
- requêtes SQL construites par concaténation ou template      -> CWE-89
- eval / exec / new Function                                 -> CWE-95
- child_process.exec, os.system, shell=True avec une variable -> CWE-78

Les références viennent uniquement de knowledge/security.json (article 4).
Chaque extrait passe par mask_secret (article 7). Renvoie un agent_response
conforme à schemas/finding.schema.json.

Utilisation : python tools/security_tools.py targets/<depot>
Scanners (branche dev) : python tools/security_tools.py {secrets|dependencies|patterns|npm|all} targets/<depot>
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from core.masking import (PRIVATE_KEY, SENSITIVE_NAME, TOKEN_FORMATS,  # noqa: E402
                          URL_CREDENTIALS, mask_secret, mask_value)
from tools.repo_files import (LOCKFILES, MAX_EVIDENCE, MAX_TEXT_SIZE,  # noqa: E402
                              is_safe, list_files, read_lines)

CATALOGUE_PATH = PROJECT_ROOT / "knowledge" / "security.json"

CODE_EXTENSIONS = {".js", ".mjs", ".cjs", ".ts", ".jsx", ".tsx", ".vue", ".py", ".ejs", ".html",
                   ".htm", ".php", ".rb", ".java", ".go", ".cs", ".sh", ".sql", ".json", ".xml"}
CONFIG_EXTENSIONS = {".yml", ".yaml", ".ini", ".cfg", ".conf", ".properties", ".toml", ".env"}
CONFIG_NAMES = {"dockerfile", "docker-compose.yml", "docker-compose.yaml", "procfile"}
ENV_TEMPLATES = ("example", "sample", "template", "dist", "defaults")
GENERATED_PARTS = {"dist", "build", "vendor", "coverage", ".next", "out"}

LIMITATIONS = [
    "Analyse statique par motifs (expressions régulières) : le flux de données n'est pas suivi "
    "d'un fichier à l'autre ; une variable non visible sur la ligne est signalée comme suspectée.",
    "Dépendances vulnérables (OSV), routes sans autorisation, accès aux ressources d'autrui (IDOR) et CSRF "
    "ne sont pas couverts par cette version de l'outil.",
    "XSS : seules les insertions HTML en JavaScript sont vérifiées (innerHTML, outerHTML, insertAdjacentHTML, "
    "document.write, dangerouslySetInnerHTML) ; les sorties de templates non échappées ne le sont pas.",
]

# --- Motifs --------------------------------------------------------------------

USER_INPUT = re.compile(
    r"\breq(?:uest)?\.(?:body|query|params|headers|cookies|args|form|values|json|GET|POST)\b"
    r"|\bprocess\.argv\b|\bsys\.argv\b|(?<![\w.])input\(")

# Secret entre guillemets dans du code : password = "xxxx", apiKey: 'xxxx'
QUOTED_SECRET = re.compile(
    rf"""\b({SENSITIVE_NAME})["']?\s*(?:=|:|=>)\s*(["'`])([^"'`\s]{{4,}})\2""", re.IGNORECASE)
# Secret non entouré de guillemets dans un fichier de configuration : JWT_SECRET=xxxx
CONFIG_SECRET = re.compile(
    rf"""^\s*(?:export\s+)?-?\s*({SENSITIVE_NAME})\s*[=:]\s*["']?([^\s"'#]{{4,}})""", re.IGNORECASE)
# Noms qui contiennent « password », « token »... sans désigner une valeur secrète.
NON_SECRET_NAME = re.compile(
    r"(label|field|placeholder|hint|message|msg|text|title|error|input|type|url|uri|endpoint|path|"
    r"route|header|name|length|policy|reset|regex|pattern|expir\w*|ttl|min|max|rounds|salt_?rounds)$",
    re.IGNORECASE)
PLACEHOLDER = re.compile(
    r"^(?:\$\{.*|\{\{.*|<.*|%.*%|x{3,}.*|\*{3,}.*|your[_-].*|.*example.*|.*placeholder.*|"
    r"null|none|undefined|true|false|process\.env.*|os\.environ.*|env\(.*|getenv.*|"
    r"[\^~>=<]*\d+(?:\.\d+)*.*|https?://.*|/.*|"
    # Valeurs fictives courantes, en anglais et en français (« a-remplacer », « votre-cle »...).
    r".*(?:remplac|[aà][_-]?changer|changez|change[_-]?me|votre|vos[_-]|exemple|"
    r"[aà][_-]?d[ée]finir|[aà][_-]?renseigner|[aà][_-]?remplir|fixme|todo|dummy).*)$",
    re.IGNORECASE)
ENV_VARIABLE = re.compile(r"^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)$")
SENSITIVE_RE = re.compile(rf"^{SENSITIVE_NAME}$", re.IGNORECASE)

CORS_PATTERNS = [
    re.compile(r"""Access-Control-Allow-Origin["']?\s*[,:=]\s*["']\*["']""", re.IGNORECASE),
    re.compile(r"""\borigin["']?\s*:\s*(?:["']\*["']|true\b)"""),
    re.compile(r"""\bcors\(\s*\)"""),
    re.compile(r"""\ballow_origins\s*=\s*\[\s*["']\*["']"""),
    re.compile(r"""\bCORS_ORIGINS?["']?\s*[:=]\s*["']?\*"""),
    re.compile(r"""\bCORS_(?:ORIGIN_)?ALLOW_ALL(?:_ORIGINS)?\s*=\s*True\b"""),
    re.compile(r"""\bCORS\(\s*app\s*\)"""),
]

# (motif, confirmé ?) : confirmé quand le motif ne peut désigner qu'un mode debug applicatif.
DEBUG_PATTERNS = [
    (re.compile(r"^\s*DEBUG\s*=\s*True\b"), True),
    (re.compile(r"\.run\([^)]*\bdebug\s*=\s*True"), True),
    (re.compile(r"""^\s*(?:export\s+)?(?:DEBUG|FLASK_DEBUG|APP_DEBUG)\s*=\s*["']?(?:true|1|on|yes)\b""",
                re.IGNORECASE), True),
    (re.compile(r"""\b(?:showStack|dumpExceptions)\s*:\s*true\b"""), True),
    (re.compile(r"""\bdebug["']?\s*:\s*true\b"""), False),
    (re.compile(r"""\.set\(\s*["']debug["']\s*,\s*true\s*\)"""), False),
]

SQL_UPPER = re.compile(r"\b(?:SELECT\s.+?\sFROM|INSERT\s+INTO|UPDATE\s+\S+\s+SET|DELETE\s+FROM)\b")
SQL_ANY = re.compile(r"\b(?:select\s.+?\sfrom|insert\s+into|update\s+\S+\s+set|delete\s+from)\b",
                     re.IGNORECASE)
SQL_CONTEXT = re.compile(r"query|sql|execute|\.raw\(|prepare", re.IGNORECASE)
SQL_DYNAMIC = re.compile(
    r"""\$\{[^}]+\}"""                    # template literal JS
    r"""|["'`]\s*\+\s*[\w(\[]"""          # "..." + variable
    r"""|[\w)\]]\s*\+\s*["'`]"""          # variable + "..."
    r"""|["'`]\s*\+\s*$"""                # "... = " + (suite à la ligne suivante)
    r"""|\bf["'][^"']*\{"""               # f-string Python
    r"""|["']\s*%\s*[\w(]"""              # "..." % valeur
    r"""|\.format\(""")

EVAL_JS = re.compile(r"(?<![\w.$])(?:eval\s*\(|new\s+Function\s*\()")
EVAL_PY = re.compile(r"(?<![\w.])(?:eval|exec)\s*\(")
LITERAL_ARG = re.compile(r"""^\s*(?:(["'])[^"'\\]*\1|`[^`$]*`)\s*[,)]""")

CHILD_PROCESS_ALIAS = re.compile(
    r"""(?:const|let|var)\s+(\w+)\s*=\s*require\(\s*["'](?:node:)?child_process["']\s*\)"""
    r"""|import\s+\*\s+as\s+(\w+)\s+from\s+["'](?:node:)?child_process["']"""
    r"""|import\s+(\w+)\s+from\s+["'](?:node:)?child_process["']""")
JS_EXEC = re.compile(r"(?<![\w$.])(?:(\w+)\.)?(exec|execSync)\s*\(")
PY_COMMAND = re.compile(r"(?<![\w.])(?:os\.system|os\.popen)\s*\(|\bsubprocess\.\w+\(.*shell\s*=\s*True")

COMMENT_LINE = re.compile(r"^\s*(?://|#|\*|/\*|<!--)")


# --- Règles : titre, référence (catalogue), impact, correction -----------------

RULES = {
    "secret": {
        "title": "Secret écrit en clair dans le dépôt", "cwe": "CWE-798",
        "impact": "Toute personne ayant accès au dépôt (ou à son historique git) peut réutiliser ce secret "
                  "pour accéder au service ou à la base de données concernés.",
        "recommendation": "Retirer la valeur du code, la révoquer puis la régénérer (elle reste dans l'historique git), "
                          "et la lire depuis une variable d'environnement ou un gestionnaire de secrets.",
    },
    "env_file": {
        "title": "Fichier .env versionné contenant des secrets", "cwe": "CWE-798",
        "impact": "Les secrets de configuration sont publiés avec le code et restent dans l'historique git.",
        "recommendation": "Retirer le fichier du suivi (git rm --cached), l'ajouter à .gitignore, fournir un "
                          ".env.example sans valeurs et révoquer les secrets exposés.",
    },
    "env_file_plain": {
        "title": "Fichier .env versionné", "cwe": "CWE-16",
        "impact": "La configuration propre à un environnement est publiée avec le code ; un secret ajouté "
                  "plus tard dans ce fichier serait commité.",
        "recommendation": "Retirer le fichier du suivi (git rm --cached), l'ajouter à .gitignore et fournir un "
                          ".env.example sans valeurs.",
    },
    "cors": {
        "title": "CORS ouvert à toutes les origines", "cwe": "CWE-942",
        "impact": "N'importe quel site peut appeler l'API depuis le navigateur d'un utilisateur et lire ses réponses.",
        "recommendation": "Limiter les origines autorisées à une liste explicite "
                          "(ex. cors({ origin: ['https://app.exemple.fr'] })) et ne jamais combiner « * » avec credentials.",
    },
    "debug": {
        "title": "Mode debug activé", "cwe": "CWE-16",
        "impact": "En production, le mode debug expose des traces d'erreur, la configuration ou une console "
                  "d'exécution à un attaquant.",
        "recommendation": "Désactiver le debug par défaut et ne l'activer que par variable d'environnement "
                          "en développement (ex. DEBUG = os.environ.get('DEBUG') == '1').",
    },
    "sql": {
        "title": "Requête SQL construite avec une variable", "cwe": "CWE-89",
        "impact": "Une valeur contrôlée par l'utilisateur peut modifier la requête : lecture, modification "
                  "ou suppression de données (injection SQL).",
        "recommendation": "Utiliser des requêtes paramétrées (placeholders ? ou $1, requêtes préparées de l'ORM) "
                          "au lieu de la concaténation, des templates ou du formatage de chaîne.",
    },
    "xss": {
        "title": "HTML injecté avec des valeurs non échappées (XSS)", "cwe": "CWE-79",
        "impact": "Une valeur contenant du HTML ou du JavaScript est interprétée par le navigateur : un attaquant "
                  "peut exécuter du script dans la session de la victime (vol de jeton, actions en son nom).",
        "recommendation": "Insérer les données avec textContent ou createElement ; si du HTML est indispensable, "
                          "échapper chaque valeur ou la nettoyer avec une bibliothèque dédiée (DOMPurify).",
    },
    "weak_hash": {
        "title": "Mot de passe haché avec un algorithme rapide ou un coût trop faible", "cwe": "CWE-916",
        "impact": "En cas de fuite de la base, les mots de passe sont retrouvés en quelques minutes par force brute "
                  "ou tables précalculées.",
        "recommendation": "Hacher les mots de passe avec Argon2id, scrypt ou bcrypt (coût d'au moins 10, sel "
                          "automatique) ; ne jamais utiliser MD5, SHA-1 ou SHA-2 seuls pour un mot de passe.",
    },
    "cookie_httponly": {
        "title": "Cookie sensible sans attribut HttpOnly", "cwe": "CWE-1004",
        "impact": "Le cookie de session ou d'authentification est lisible par JavaScript : une faille XSS suffit "
                  "à le voler.",
        "recommendation": "Poser httpOnly: true (ainsi que secure: true et sameSite) sur tout cookie qui porte "
                          "une session ou un jeton.",
    },
    "cookie_secure": {
        "title": "Cookie sensible sans attribut Secure", "cwe": "CWE-614",
        "impact": "Le cookie de session peut être envoyé en HTTP non chiffré et intercepté sur le réseau.",
        "recommendation": "Poser secure: true sur les cookies de session en production (express-session : "
                          "cookie: { secure: true }, avec app.set('trust proxy', 1) derrière un proxy).",
    },
    "eval": {
        "title": "Exécution dynamique de code (eval, exec, new Function)", "cwe": "CWE-95",
        "impact": "Si la chaîne évaluée contient une donnée externe, un attaquant peut exécuter du code "
                  "arbitraire sur le serveur ou dans le navigateur.",
        "recommendation": "Supprimer eval, exec et new Function ; utiliser JSON.parse, ast.literal_eval ou une "
                          "table de correspondance explicite des opérations autorisées.",
    },
    "command": {
        "title": "Commande système construite avec une variable", "cwe": "CWE-78",
        "impact": "Une valeur externe interprétée par le shell permet d'exécuter des commandes arbitraires "
                  "sur le serveur (injection de commande).",
        "recommendation": "Remplacer exec par execFile ou spawn avec une liste d'arguments et sans shell "
                          "(subprocess.run([...]) sans shell=True en Python), et valider l'entrée par liste blanche.",
    },
}

SUGGESTED_FIX = {
    ("sql", "js"): 'db.query("SELECT ... WHERE id = ?", [valeur]);',
    ("sql", "py"): 'cursor.execute("SELECT ... WHERE id = %s", (valeur,))',
    ("command", "js"): 'execFile("commande", [argument], callback);',
    ("command", "py"): 'subprocess.run(["commande", argument], check=True)',
    ("xss", "js"): "element.textContent = valeur;",
    ("weak_hash", "js"): "const empreinte = await bcrypt.hash(motDePasse, 12);",
    ("weak_hash", "py"): "empreinte = argon2.PasswordHasher().hash(mot_de_passe)",
    ("cookie_httponly", "js"): 'res.cookie("token", jeton, { httpOnly: true, secure: true, sameSite: "strict" });',
    ("cookie_secure", "js"): 'cookie: { httpOnly: true, secure: true, sameSite: "lax" }',
}


def load_references(path: Path = CATALOGUE_PATH) -> dict:
    """Renvoie {id CWE: {"id", "url"}} depuis le catalogue local (seule source autorisée)."""
    with open(path, encoding="utf-8") as fichier:
        catalogue = json.load(fichier)
    return {e["id"]: {"id": e["id"], "url": e["source"]} for e in catalogue if e.get("id") and e.get("source")}


def safe_evidence(text: str, secret: str | None = None) -> str:
    """Extrait masqué ; si un secret détecté échappe à mask_secret, il est masqué explicitement."""
    masque = mask_secret(text.strip()) or ""
    if secret and secret in masque:
        masque = masque.replace(secret, mask_value(secret))
    return masque[:MAX_EVIDENCE]


def make_finding(ctx: dict, rule: str, line: int | None, evidence: str, description: str,
                 severity: str, status: str = "confirmed", confidence: str = "high",
                 line_end: int | None = None) -> dict:
    """Construit un finding conforme au schéma commun."""
    regle = RULES[rule]
    langage = "py" if ctx["path"].endswith(".py") else "js"
    return {
        "axis": "security",
        "title": regle["title"],
        "severity": severity,
        "status": status,
        "confidence": confidence,
        "file": ctx["path"],
        "line_start": line,
        "line_end": line_end if line_end is not None else line,
        "evidence": evidence,
        "description": description,
        "impact": regle["impact"],
        "reference": ctx["refs"].get(regle["cwe"]),
        "recommendation": regle["recommendation"],
        "suggested_fix": SUGGESTED_FIX.get((rule, langage)),
        "detected_by": ["python"],
    }


def is_test_path(relative: str) -> bool:
    """Fichier de test, de démonstration ou d'exemple : un secret y est moins certain."""
    return bool(re.search(r"(^|/)(tests?|__tests__|spec|fixtures?|mocks?|examples?|docs?)(/|$)|\.(test|spec)\.",
                          relative, re.IGNORECASE))


# --- Détections ----------------------------------------------------------------

def check_secrets(ctx: dict, lines: list[str], config: bool) -> list[dict]:
    """Secrets en clair : clés privées, formats de jetons, identifiants d'URL, affectations sensibles."""
    resultats, vues = [], set()
    test = is_test_path(ctx["path"])
    modele = is_env_template(Path(ctx["path"]).name)
    for numero, ligne in enumerate(lines, start=1):
        trouve = None  # (secret, description, confiance)
        if PRIVATE_KEY.search(ligne) and "BEGIN" in ligne:
            trouve = (None, "Clé privée PEM présente dans un fichier du dépôt.", "high")
        elif (m := TOKEN_FORMATS.search(ligne)):
            trouve = (m.group(1), "Jeton au format reconnaissable (fournisseur connu) écrit en clair.", "high")
        elif (m := URL_CREDENTIALS.search(ligne)) and not PLACEHOLDER.match(m.group(2)) \
                and m.group(2).lower() not in {"password", "pass", "pwd", "secret", "mdp"}:
            trouve = (m.group(2), "Identifiants (utilisateur:mot de passe) écrits dans une URL de connexion.", "high")
        else:
            motif = CONFIG_SECRET if config else QUOTED_SECRET
            m = motif.search(ligne)
            if m:
                nom, valeur = m.group(1), m.group(m.lastindex)
                if not NON_SECRET_NAME.search(nom) and not PLACEHOLDER.match(valeur):
                    trouve = (valeur, f"Valeur littérale affectée à « {nom} », nom désignant un secret.", "medium")
        if not trouve or numero in vues:
            continue
        vues.add(numero)
        secret, description, confiance = trouve
        if modele and confiance != "high":
            # Fichier modèle (.env.example...) : il est fait pour être versionné et contient
            # en général des valeurs d'exemple. Un format de jeton réel (confiance haute) reste critique.
            resultats.append(make_finding(
                ctx, "secret", numero, safe_evidence(ligne, secret),
                description + " Fichier modèle d'environnement : la valeur est peut-être un exemple, "
                "à vérifier.", severity="minor", status="suspected", confidence="low"))
            continue
        resultats.append(make_finding(
            ctx, "secret", numero, safe_evidence(ligne, secret), description,
            severity="major" if test else "critical",
            status="suspected" if test else "confirmed",
            confidence="low" if test else confiance))
    return resultats


def check_env_file(ctx: dict, lines: list[str], versioned: bool) -> list[dict]:
    """Un fichier .env (hors .env.example) présent dans le dépôt : un seul constat, secrets listés masqués."""
    variables, sensibles = [], []
    for numero, ligne in enumerate(lines, start=1):
        m = ENV_VARIABLE.match(ligne)
        if not m or ligne.lstrip().startswith("#"):
            continue
        nom, valeur = m.group(1), m.group(2).strip().strip("\"'")
        variables.append(nom)
        if valeur and (SENSITIVE_RE.match(nom) or URL_CREDENTIALS.search(valeur)) and not PLACEHOLDER.match(valeur):
            sensibles.append((numero, ligne, valeur))
    if not variables:
        return []
    statut = "confirmed" if versioned else "suspected"
    origine = "listé par git ls-files" if versioned else "présent dans le dossier (versionnement non vérifiable)"
    if sensibles:
        extrait = "\n".join(safe_evidence(l, v) for _, l, v in sensibles[:10])
        noms = ", ".join(ENV_VARIABLE.match(l).group(1) for _, l, _ in sensibles)
        return [make_finding(ctx, "env_file", sensibles[0][0], extrait,
                             f"Fichier {ctx['path']} {origine}, avec {len(sensibles)} valeur(s) sensible(s) : {noms}.",
                             severity="critical", status=statut, line_end=sensibles[-1][0] if len(sensibles) <= 10
                             else sensibles[9][0])]
    return [make_finding(ctx, "env_file_plain", None, f"Variables définies : {', '.join(variables[:20])}",
                         f"Fichier {ctx['path']} {origine} ({len(variables)} variable(s), aucune valeur sensible reconnue).",
                         severity="minor", status=statut, confidence="medium")]


def check_code(ctx: dict, lines: list[str]) -> list[dict]:
    """CORS, debug, SQL dynamique, eval/exec et commandes système, ligne par ligne."""
    resultats = []
    chemin = ctx["path"]
    python = chemin.endswith(".py")
    texte = "\n".join(lines)
    alias = {a for m in CHILD_PROCESS_ALIAS.finditer(texte) for a in m.groups() if a}
    child_process = "child_process" in texte

    for numero, ligne in enumerate(lines, start=1):
        if COMMENT_LINE.match(ligne) and not chemin.endswith((".env", ".yml", ".yaml")):
            continue
        extrait = safe_evidence(ligne)
        entree = USER_INPUT.search(ligne)

        if any(p.search(ligne) for p in CORS_PATTERNS):
            resultats.append(make_finding(ctx, "cors", numero, extrait,
                                          "La configuration CORS autorise n'importe quelle origine.",
                                          severity="major"))

        for motif, certain in DEBUG_PATTERNS:
            if motif.search(ligne):
                resultats.append(make_finding(
                    ctx, "debug", numero, extrait, "Le mode debug est activé en dur dans le code ou la configuration.",
                    severity="major" if certain else "minor",
                    status="confirmed" if certain else "suspected",
                    confidence="high" if certain else "low"))
                break

        sql = SQL_UPPER.search(ligne) or (SQL_ANY.search(ligne) and SQL_CONTEXT.search(ligne))
        if sql and SQL_DYNAMIC.search(ligne):
            resultats.append(make_finding(
                ctx, "sql", numero, extrait,
                "Requête SQL assemblée par concaténation, template ou formatage avec une variable"
                + (" issue de la requête HTTP ou de la ligne de commande." if entree else "."),
                severity="critical" if entree else "major",
                status="confirmed" if entree else "suspected",
                confidence="high" if entree else "medium"))

        m = (EVAL_PY if python else EVAL_JS).search(ligne)
        if m and not LITERAL_ARG.match(ligne[m.end():]):
            resultats.append(make_finding(
                ctx, "eval", numero, extrait,
                f"Appel à {m.group(0).rstrip('( ')} sur une valeur non littérale"
                + (" issue de l'entrée utilisateur." if entree else "."),
                severity="critical" if entree else "major",
                status="confirmed" if entree else "suspected",
                confidence="high" if entree else "medium"))

        commande = None
        if python:
            commande = PY_COMMAND.search(ligne)
        elif child_process:
            for mm in JS_EXEC.finditer(ligne):
                prefixe = mm.group(1)
                if prefixe in (None, "child_process") or prefixe in alias:
                    commande = mm
                    break
        if commande and not LITERAL_ARG.match(ligne[commande.end():]):
            resultats.append(make_finding(
                ctx, "command", numero, extrait,
                "Commande système exécutée via un shell avec une valeur non littérale"
                + (" issue de l'entrée utilisateur." if entree else "."),
                severity="critical" if entree else "major",
                status="confirmed" if entree else "suspected",
                confidence="high" if entree else "medium"))
    return resultats


# --- XSS, hachage des mots de passe, cookies (motifs sur plusieurs lignes) -------

WEB_EXTENSIONS = {".js", ".mjs", ".cjs", ".ts", ".jsx", ".tsx", ".vue", ".html", ".htm", ".ejs"}

HTML_SINK = re.compile(
    r"\.(?P<s1>innerHTML|outerHTML)\s*\+?=(?!=)\s*(?P<r1>.*)"
    r"|\.(?P<s2>insertAdjacentHTML)\(\s*[^,]+,\s*(?P<r2>.*)"
    r"|\b(?P<s3>document\.writeln|document\.write)\(\s*(?P<r3>.*)"
    r"|(?P<s4>dangerouslySetInnerHTML)\s*=\s*\{\{\s*__html\s*:\s*(?P<r4>.*)")
PURE_LITERAL = re.compile(r"""^\s*(?:(["'])[^"'\\]*\1)?\s*[;),}]*\s*$""")
TEMPLATE_EXPR = re.compile(r"\$\{([^}]*)\}")
SANITIZER = re.compile(r"escape|sanitiz|purify|encodeHTML|encodeURIComponent|[eé]chapp|textContent", re.IGNORECASE)
CLIENT_SOURCE = re.compile(r"\blocation\.|URLSearchParams|\.value\b|document\.cookie|\breq(?:uest)?\.(?:body|query|params)"
                           r"|\.hash\b|\bevent\.data\b|\bsearchParams\b|\b\w*[pP]arams\.get\(")
TRAILING_COMMENT = re.compile(r"\s+(?://\s.*|/\*.*\*/\s*)$")

HASH_FAST = re.compile(r"""createHash\(\s*["'](md5|sha1|sha256|sha384|sha512)["']"""
                       r"""|\bhashlib\.(md5|sha1|sha256|sha384|sha512)\("""
                       r"""|(?<![\w.$])(md5|sha1)\(""", re.IGNORECASE)
PASSWORD_CONTEXT = re.compile(r"passw(?:or)?d|\bpwd\b|mot_?de_?passe|motdepasse|\bmdp\b", re.IGNORECASE)
BCRYPT_COST = re.compile(r"""\bgenSalt(?:Sync)?\(\s*(\d+)|\bhash(?:Sync)?\(\s*[^,()]+,\s*(\d+)\s*[,)]""")
PBKDF2_ITERATIONS = re.compile(r"""pbkdf2(?:Sync)?\(\s*[^,]+,\s*[^,]+,\s*(\d+)"""
                               r"""|pbkdf2_hmac\(\s*[^,]+,\s*[^,]+,\s*[^,]+,\s*(\d+)""")
BCRYPT_MIN_COST = 10
PBKDF2_MIN_ITERATIONS = 10_000

COOKIE_FLAG_FALSE = re.compile(r"""\b(httpOnly|secure)["']?\s*:\s*false\b""", re.IGNORECASE)
RES_COOKIE = re.compile(r"""\bres\.cookie\(\s*(["'`])([^"'`]+)\1""")
SESSION_CALL = re.compile(r"""\b(?:session|cookieSession)\(\s*\{""")
SESSION_LIB = re.compile(r"""(?:require\(\s*|from\s+)["'](?:express-session|cookie-session)["']""")
SENSITIVE_COOKIE = re.compile(r"token|session|sess|sid|auth|jwt|connect|remember", re.IGNORECASE)


def gather(lines: list[str], index: int, colonne: int, ouvrant: str, fermant: str,
           max_lignes: int = 40) -> tuple[str, int]:
    """Texte de l'appel ou du bloc qui s'ouvre en (index, colonne), jusqu'à sa fermeture (approché)."""
    profondeur, morceaux = 0, []
    for j in range(index, min(len(lines), index + max_lignes)):
        segment = lines[j][colonne:] if j == index else lines[j]
        for k, c in enumerate(segment):
            if c == ouvrant:
                profondeur += 1
            elif c == fermant:
                profondeur -= 1
                if profondeur == 0:
                    morceaux.append(segment[:k + 1])
                    return "\n".join(morceaux), j
        morceaux.append(segment)
    return "\n".join(morceaux), min(len(lines), index + max_lignes) - 1


def html_payload(lines: list[str], index: int, rhs: str) -> tuple[str, bool, int]:
    """Valeur insérée comme HTML : (texte, contient un template littéral, index de la dernière ligne).

    Le template peut ne pas commencer la valeur (ex. liste.map((r) => `...`).join("")).
    """
    rhs = TRAILING_COMMENT.sub("", rhs.strip())
    if "`" not in rhs:
        return rhs, False, index
    reste = rhs[rhs.index("`") + 1:]
    if "`" in reste:
        return reste[:reste.index("`")], True, index
    morceaux = [reste]
    for j in range(index + 1, min(len(lines), index + 60)):
        if "`" in lines[j]:
            morceaux.append(lines[j][:lines[j].index("`")])
            return "\n".join(morceaux), True, j
        morceaux.append(lines[j])
    return "\n".join(morceaux), True, index


def check_xss(ctx: dict, lines: list[str]) -> list[dict]:
    """CWE-79 : innerHTML, outerHTML, insertAdjacentHTML, document.write ou dangerouslySetInnerHTML
    alimentés par une valeur non littérale et non échappée."""
    resultats = []
    for i, ligne in enumerate(lines):
        if COMMENT_LINE.match(ligne):
            continue
        m = HTML_SINK.search(ligne)
        if not m:
            continue
        puits = next(m.group(f"s{k}") for k in range(1, 5) if m.group(f"s{k}"))
        rhs = next(m.group(f"r{k}") for k in range(1, 5) if m.group(f"s{k}"))
        valeur, template, fin = html_payload(lines, i, rhs)
        if template:
            dangereux = [e.strip() for e in TEMPLATE_EXPR.findall(valeur) if not SANITIZER.search(e)]
        elif PURE_LITERAL.match(valeur) or SANITIZER.search(valeur):
            dangereux = []
        else:
            # Retire la fin de l'appel ou de l'attribut JSX : ...) ; ou }} />
            dangereux = [re.sub(r"\s*(?:\}\}\s*/?>?|\)?\s*;)\s*$", "", valeur.strip())]
        if not dangereux:
            continue
        source = CLIENT_SOURCE.search(valeur if template else "\n".join(lines[i:fin + 1]))
        resultats.append(make_finding(
            ctx, "xss", i + 1, safe_evidence(ligne),
            f"{puits} reçoit des valeurs insérées sans échappement : {', '.join(dangereux)[:150]}"
            + (" (dont une donnée contrôlée par l'utilisateur)." if source else "."),
            severity="major", status="confirmed" if source else "suspected",
            confidence="high" if source else "medium", line_end=fin + 1))
    return resultats


def check_password_hashing(ctx: dict, lines: list[str]) -> list[dict]:
    """CWE-916 : MD5, SHA-1 ou SHA-2 appliqué à un mot de passe ; bcrypt ou PBKDF2 avec un coût trop faible."""
    resultats = []
    texte = "\n".join(lines)
    bcrypt = "bcrypt" in texte
    for i, ligne in enumerate(lines):
        if COMMENT_LINE.match(ligne):
            continue
        fenetre = "\n".join(lines[max(0, i - 6):i + 7])
        m = HASH_FAST.search(ligne)
        if m and PASSWORD_CONTEXT.search(fenetre):
            algo = next(g for g in m.groups() if g).upper()
            resultats.append(make_finding(
                ctx, "weak_hash", i + 1, safe_evidence(ligne),
                f"Mot de passe haché avec {algo}, algorithme rapide sans coût de calcul"
                + (" (sur la ligne même)." if PASSWORD_CONTEXT.search(ligne) else " (mot de passe manipulé à proximité)."),
                severity="critical" if algo in ("MD5", "SHA1") else "major",
                confidence="high" if PASSWORD_CONTEXT.search(ligne) else "medium"))
            continue
        c = BCRYPT_COST.search(ligne) if bcrypt else None
        if c and int(next(g for g in c.groups() if g)) < BCRYPT_MIN_COST:
            resultats.append(make_finding(
                ctx, "weak_hash", i + 1, safe_evidence(ligne),
                f"bcrypt utilisé avec un coût de {next(g for g in c.groups() if g)} (minimum recommandé : "
                f"{BCRYPT_MIN_COST}).", severity="major"))
            continue
        p = PBKDF2_ITERATIONS.search(ligne)
        if p and int(next(g for g in p.groups() if g)) < PBKDF2_MIN_ITERATIONS:
            resultats.append(make_finding(
                ctx, "weak_hash", i + 1, safe_evidence(ligne),
                f"PBKDF2 utilisé avec {next(g for g in p.groups() if g)} itérations (moins de "
                f"{PBKDF2_MIN_ITERATIONS}).", severity="major", confidence="medium"))
    return resultats


def check_cookies(ctx: dict, lines: list[str]) -> list[dict]:
    """CWE-1004 / CWE-614 : httpOnly ou secure à false, res.cookie() sensible sans httpOnly ni secure,
    session express-session ou cookie-session sans cookie.secure."""
    texte = "\n".join(lines)
    if not re.search(r"cookie|session", texte, re.IGNORECASE):
        return []
    resultats = []
    session_lib = SESSION_LIB.search(texte)
    for i, ligne in enumerate(lines):
        if COMMENT_LINE.match(ligne):
            continue
        f = COOKIE_FLAG_FALSE.search(ligne)
        if f and not re.search(r"process\.env|NODE_ENV", ligne):
            regle = "cookie_httponly" if f.group(1).lower() == "httponly" else "cookie_secure"
            resultats.append(make_finding(
                ctx, regle, i + 1, safe_evidence(ligne),
                f"Option {f.group(1)} explicitement désactivée sur un cookie.",
                severity="major", confidence="high" if regle == "cookie_httponly" else "medium"))
            continue

        c = RES_COOKIE.search(ligne)
        if c and SENSITIVE_COOKIE.search(c.group(2)):
            appel, fin = gather(lines, i, c.start() + len("res.cookie"), "(", ")")
            if COOKIE_FLAG_FALSE.search(appel):
                continue  # signalé par la règle explicite ci-dessus
            sans_httponly = not re.search(r"httpOnly\s*:\s*true", appel, re.IGNORECASE)
            sans_secure = not re.search(r"\bsecure\s*:", appel, re.IGNORECASE)
            if sans_httponly or sans_secure:
                manque = " et ".join(n for n, absent in (("httpOnly", sans_httponly), ("secure", sans_secure)) if absent)
                resultats.append(make_finding(
                    ctx, "cookie_httponly" if sans_httponly else "cookie_secure", i + 1, safe_evidence(ligne),
                    f"Le cookie « {c.group(2)} » est posé sans {manque}.",
                    severity="major", status="confirmed" if sans_httponly else "suspected",
                    confidence="high" if sans_httponly else "medium", line_end=fin + 1))
            continue

        s = SESSION_CALL.search(ligne) if session_lib else None
        if s:
            bloc, fin = gather(lines, i, s.end() - 1, "{", "}")
            if COOKIE_FLAG_FALSE.search(bloc) or re.search(r"\bsecure\s*:", bloc, re.IGNORECASE):
                continue  # secure présent, ou désactivé et signalé par la règle explicite
            resultats.append(make_finding(
                ctx, "cookie_secure", i + 1, safe_evidence(ligne),
                "Configuration de session sans cookie.secure : avec express-session ou cookie-session, le "
                "cookie de session est alors aussi envoyé en HTTP (secure vaut false par défaut).",
                severity="major", status="suspected", confidence="medium", line_end=fin + 1))
    return resultats


def check_web(ctx: dict, lines: list[str], extension: str) -> list[dict]:
    """Règles sur plusieurs lignes : XSS (fichiers web), hachage des mots de passe, cookies."""
    resultats = []
    if extension in WEB_EXTENSIONS:
        resultats += check_xss(ctx, lines)
        resultats += check_cookies(ctx, lines)
    if extension in WEB_EXTENSIONS or extension == ".py":
        resultats += check_password_hashing(ctx, lines)
    return resultats


# --- Point d'entrée --------------------------------------------------------------

def is_env_file(nom: str) -> bool:
    nom = nom.lower()
    return (nom == ".env" or nom.startswith(".env.")) and not nom.endswith(ENV_TEMPLATES)


def is_env_template(nom: str) -> bool:
    """Fichier modèle d'environnement versionné volontairement : .env.example, .env.sample..."""
    nom = nom.lower()
    return nom.startswith(".env") and nom.endswith(ENV_TEMPLATES)


def analyze_repo(repo: Path) -> dict:
    """Analyse sécurité d'un dépôt ; renvoie un agent_response (findings, analyzed_files, limitations, errors)."""
    response = {"findings": [], "analyzed_files": [], "limitations": list(LIMITATIONS), "errors": []}
    repo = Path(repo).resolve()
    if not repo.is_dir():
        response["errors"].append(f"Dépôt introuvable : {repo.name}")
        return response
    try:
        refs = load_references()
    except (OSError, ValueError, KeyError) as exc:
        response["errors"].append(f"Catalogue knowledge/security.json illisible ({exc.__class__.__name__}).")
        refs = {}

    listing = list_files(repo)
    if not listing["versioned"]:
        response["limitations"].append("Dossier hors dépôt git : tous les fichiers présents sont analysés "
                                        "(versionnement non vérifiable).")
    ignores = {"générés ou minifiés": 0, "de plus de 1 Mo": 0, "binaires": 0}

    for relative in listing["files"]:
        if not is_safe(repo, relative):
            continue
        chemin = repo / relative
        nom = chemin.name
        extension = chemin.suffix.lower()
        env = is_env_file(nom)
        config = env or extension in CONFIG_EXTENSIONS or nom.lower() in CONFIG_NAMES or nom.lower().startswith(".env")
        if not (env or config or extension in CODE_EXTENSIONS) or nom in LOCKFILES:
            continue
        if GENERATED_PARTS & set(Path(relative).parts[:-1]) or ".min." in nom:
            ignores["générés ou minifiés"] += 1
            continue
        if chemin.stat().st_size > MAX_TEXT_SIZE:
            ignores["de plus de 1 Mo"] += 1
            continue
        try:
            lines = read_lines(chemin)
        except OSError as exc:
            response["errors"].append(f"{relative} illisible ({exc.__class__.__name__}).")
            continue
        if lines is None:
            ignores["binaires"] += 1
            continue

        ctx = {"path": relative, "refs": refs}
        response["analyzed_files"].append(relative)
        try:
            if env:
                response["findings"] += check_env_file(ctx, lines, listing["versioned"])
            elif nom != "package.json":
                response["findings"] += check_secrets(ctx, lines, config)
            if nom != "package.json":
                response["findings"] += check_code(ctx, lines)
                response["findings"] += check_web(ctx, lines, extension)
        except Exception as exc:  # une règle qui plante ne bloque pas les autres fichiers
            response["errors"].append(f"{relative} : analyse interrompue ({exc.__class__.__name__}: {exc}).")

    for raison, nombre in ignores.items():
        if nombre:
            response["limitations"].append(f"{nombre} fichier(s) {raison} non analysé(s).")
    response["findings"].sort(key=lambda f: (f["file"], f["line_start"] or 0))
    return response


# --- Aides du membre sécurité (branche dev) : scanners pour l'agent OpenCode -----
# Sortie des scanners = indices à vérifier, pas un verdict. Non utilisées par analyze_repo.
# Utilisation : python tools/security_tools.py {secrets|dependencies|patterns|npm|all} targets/<depot>

ROOT = Path(__file__).resolve().parents[1]
VERSION = re.compile(r'^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$')
SKIP = {'.git', 'node_modules', '.venv', '__pycache__'}


def files(repo):
    root = Path(repo).resolve()
    if not root.is_dir():
        raise ValueError('Repository not found')
    for directory, dirs, names in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not (Path(directory)/d).is_symlink())
        for name in sorted(names):
            p = Path(directory)/name
            if not p.is_symlink() and p.resolve().is_relative_to(root) and p.is_file():
                yield p


def scan_secrets(repo):
    root = Path(repo).resolve()
    exe = shutil.which('gitleaks')
    if not exe:
        return {'status':'unavailable','findings':[], 'errors':['Gitleaks missing from PATH']}
    try:
        # Never pass scanner excerpts or raw Secret/Match fields to the agent.
        proc = subprocess.run([exe,'dir',str(root),'--redact=100','--report-format','json',
                               '--report-path','-','--no-banner','--ignore-gitleaks-allow',
                               '--exit-code','10'], capture_output=True, encoding='utf-8',
                              errors='replace', timeout=120, cwd=ROOT)
        if proc.returncode not in (0,10):
            raise RuntimeError('scanner failed')
        raw = json.loads(proc.stdout) if proc.stdout.strip() else []
        if proc.returncode == 10 and not raw:
            raise RuntimeError('missing scanner results')
        findings = []
        for item in raw or []:
            p = Path(item['File'])
            p = (root/p).resolve() if not p.is_absolute() else p.resolve()
            if not p.is_relative_to(root):
                continue
            findings.append({'file':p.relative_to(root).as_posix(),
                             'line_start':item.get('StartLine'), 'line_end':item.get('EndLine'),
                             'rule':item.get('RuleID'), 'secret':'[REDACTED]'})
        return {'status':'completed','findings':findings,'errors':[]}
    except Exception as exc:
        return {'status':'error','findings':[],'errors':[type(exc).__name__]}


def check_dependencies(repo):
    root = Path(repo).resolve()
    queries = {}
    limitations, errors = [], []
    all_files = list(files(root))
    locks = {p.parent:p for p in all_files if p.name == 'package-lock.json'}
    manifests = {p.parent:p for p in all_files if p.name == 'package.json'}
    def add(name, version, path, mode):
        if isinstance(version,str) and VERSION.fullmatch(version):
            queries.setdefault((name,version),set()).add((path.relative_to(root).as_posix(),mode))
        else:
            limitations.append(f'{path.relative_to(root).as_posix()}: {name}: unresolved version range or non-registry dependency')
    for directory, path in locks.items():
        try:
            data = json.loads(path.read_text(encoding='utf-8-sig'))
            if 'packages' in data:
                for key, info in data['packages'].items():
                    if 'node_modules/' in key and not info.get('link'):
                        add(info.get('name') or key.rsplit('node_modules/',1)[-1],info.get('version'),path,'resolved')
            else:
                def walk(items):
                    for name, info in items.items():
                        add(name,info.get('version'),path,'resolved')
                        walk(info.get('dependencies',{}))
                walk(data.get('dependencies',{}))
        except Exception as exc:
            errors.append(f'{path.relative_to(root).as_posix()}: {type(exc).__name__}')
    for directory, path in manifests.items():
        if directory in locks:
            continue
        limitations.append(f'{path.relative_to(root).as_posix()}: no npm lockfile; installed and transitive versions unknown')
        try:
            data = json.loads(path.read_text(encoding='utf-8-sig'))
            for section in ('dependencies','devDependencies','optionalDependencies','peerDependencies'):
                for name, version in data.get(section,{}).items():
                    add(name,version,path,'declared_exact')
        except Exception as exc:
            errors.append(f'{path.relative_to(root).as_posix()}: {type(exc).__name__}')
    if not locks and not manifests:
        limitations.append('No npm manifest or lockfile found')
    findings, checked = [], 0
    keys = sorted(queries)
    for i in range(0,len(keys),100):
        batch = keys[i:i+100]
        try:
            import requests
            response = requests.post('https://api.osv.dev/v1/querybatch',json={'queries':[
                {'package':{'name':name,'ecosystem':'npm'},'version':version} for name,version in batch]},timeout=(5,25))
            response.raise_for_status()
            results = response.json()['results']
            if len(results) != len(batch):
                raise ValueError('incomplete OSV response')
            for (name,version), result in zip(batch,results):
                if result.get('next_page_token'):
                    errors.append(f'{name}: OSV response incomplete (pagination)')
                    continue
                checked += 1
                for vuln in result.get('vulns',[]):
                    vid = vuln['id']
                    for file,mode in sorted(queries[name,version]):
                        findings.append({'package':name,'version':version,'file':file,
                                         'version_source':mode,'vulnerability_id':vid,
                                         'reference':f'https://osv.dev/vulnerability/{vid}'})
        except Exception as exc:
            errors.append(f'OSV batch failed: {type(exc).__name__}')
    status = 'partial' if errors or limitations else 'completed'
    if not checked:
        status = 'error' if errors else 'unavailable'
    return {'status':status,'dependencies_checked':checked,'findings':findings,
            'limitations':limitations,'errors':errors}


PATTERNS = {
    'express_route':r'\b(?:app|router)\s*\.\s*(?:get|post|put|patch|delete|all|use)\s*\(',
    'unescaped_ejs':r'<%-',
    'html_sink':r'\b(?:innerHTML|outerHTML|dangerouslySetInnerHTML|document\.write)\b',
    'command_sink':r'\b(?:exec|execSync|spawn|spawnSync)\s*\(',
    'sql_candidate':r'\b(?:SELECT|INSERT|UPDATE|DELETE)\b',
    'secret_assignment':r'(?i)\b[\w-]*(?:password|secret|token|api[_-]?key)[\w-]*\s*[:=]',
}


def scan_patterns(repo):
    root = Path(repo).resolve()
    hits = []
    for p in files(root):
        if 'dist' in p.relative_to(root).parts or p.stat().st_size > 500_000:
            continue
        if p.suffix.lower() not in {'.js','.jsx','.ts','.tsx','.ejs','.html','.json','.conf'} and not p.name.startswith('.env'):
            continue
        for number,line in enumerate(p.read_text(encoding='utf-8',errors='replace').splitlines(),1):
            for rule,pattern in PATTERNS.items():
                if re.search(pattern,line):
                    hits.append({'file':p.relative_to(root).as_posix(),'line':number,'rule':rule})
    return {'status':'completed','findings':hits,'limitations':['Heuristic indicators only; generated and large files skipped.']}


DEV_ACTIONS = ("secrets", "dependencies", "patterns", "npm", "all")


def scanners_main(argv: list[str]) -> int:
    """CLI des scanners (branche dev) : affiche le JSON des actions demandées."""
    import argparse
    from tools.npm_audit import scan_npm
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=DEV_ACTIONS)
    parser.add_argument("repo")
    args = parser.parse_args(argv)
    repo = Path(args.repo).resolve()
    targets = (ROOT / "targets").resolve()
    if not repo.is_dir() or not repo.is_relative_to(targets) or repo == targets:
        parser.error("Choose a repository inside targets/")
    actions = {"secrets": scan_secrets, "dependencies": check_dependencies,
               "patterns": scan_patterns, "npm": scan_npm}
    result = {k: f(repo) for k, f in actions.items() if args.action in (k, "all")}
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return 0


def main(argv: list[str] | None = None) -> int:
    """Affiche l'agent_response sécurité du dépôt passé en argument."""
    import argparse
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] in DEV_ACTIONS:
        return scanners_main(argv)
    parser = argparse.ArgumentParser(description="Analyse statique de sécurité d'un dépôt (Python pur).")
    parser.add_argument("repo", type=Path)
    args = parser.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(analyze_repo(args.repo), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
