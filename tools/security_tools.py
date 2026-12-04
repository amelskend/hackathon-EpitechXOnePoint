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
"""

from __future__ import annotations

import json
import re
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
    "Dépendances vulnérables (OSV), routes sans autorisation, CSRF et XSS ne sont pas couverts "
    "par cette version minimale de l'outil.",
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
    r"[\^~>=<]*\d+(?:\.\d+)*.*|https?://.*|/.*)$",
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


# --- Point d'entrée --------------------------------------------------------------

def is_env_file(nom: str) -> bool:
    nom = nom.lower()
    return (nom == ".env" or nom.startswith(".env.")) and not nom.endswith(ENV_TEMPLATES)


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
        except Exception as exc:  # une règle qui plante ne bloque pas les autres fichiers
            response["errors"].append(f"{relative} : analyse interrompue ({exc.__class__.__name__}: {exc}).")

    for raison, nombre in ignores.items():
        if nombre:
            response["limitations"].append(f"{nombre} fichier(s) {raison} non analysé(s).")
    response["findings"].sort(key=lambda f: (f["file"], f["line_start"] or 0))
    return response


def main(argv: list[str] | None = None) -> int:
    """Affiche l'agent_response sécurité du dépôt passé en argument."""
    import argparse
    parser = argparse.ArgumentParser(description="Analyse statique de sécurité d'un dépôt (Python pur).")
    parser.add_argument("repo", type=Path)
    args = parser.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(analyze_repo(args.repo), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
