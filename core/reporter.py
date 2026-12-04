"""Reporter : génère les rapports Markdown et JSON à partir des findings validés.

Responsable : Membre 2 (tâches T17 et T18).
Références : specs/Plan.md §6G, specs/spec.md US5, constitution articles 2, 6, 7 et 9.

Le reporter met en forme ce qu'il reçoit, sans rien inventer ni appeler le modèle.
Il écrit trois fichiers dans reports/<depot>/ : findings.json, coverage.json et audit.md.

Format attendu de `coverage` (construit par main.py, T14). Toutes les clés sont facultatives :
    {
      "model": "qwen3.5:4b",                       # modèle réellement utilisé
      "tools": ["python", "gitleaks"],             # outils lancés
      "commit": "<sha>",                           # sinon lu avec git dans le dépôt
      "axes": {                                    # un bloc par axe lancé
        "security": {"analyzed_files": [...], "limitations": [...], "errors": [...],
                     "not_applicable": None},      # ou la raison, ex. "aucun fichier HTML"
        "accessibility": {...},
        "green-it": {...}
      },
      "excluded": [{"file": "dist/app.js", "reason": "code généré"}],     # explorer
      "rejected": [{"axis": "...", "file": "...", "line_start": 3,
                    "title": "...", "reason": "ligne inexistante"}],     # validator
      "limitations": [...],                        # limites globales
      "errors": [...]                              # erreurs globales (explorer, validator)
    }
- Un axe absent de "axes" est signalé comme « non lancé », donc en erreur (constitution, article 2).
- Un axe est non applicable si "not_applicable" est rempli, ou si une de ses limites
  commence par « Axe … non applicable » (format des outils d'axe).
"""

from __future__ import annotations

import json
import os
import re
import subprocess
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from core.dashboard import build_dashboard
from core.masking import mask_data

PROJECT_ROOT = Path(__file__).resolve().parent.parent
REPORTS_ROOT = PROJECT_ROOT / "reports"
TARGETS_ROOT = PROJECT_ROOT / "targets"

AXES = ("security", "accessibility", "green-it")
AXIS_LABELS = {"security": "Sécurité", "accessibility": "Accessibilité", "green-it": "Green IT"}
SEVERITIES = ("critical", "major", "minor")
SEVERITY_LABELS = {"critical": "Critique", "major": "Majeure", "minor": "Mineure"}
CONFIDENCE_LABELS = {"high": "haute", "medium": "moyenne", "low": "faible"}
STATUS_LABELS = {
    "analyzed": "analysé",
    "error": "en erreur",
    "partial": "en erreur (résultats partiels)",
    "not_applicable": "non applicable",
    "not_run": "non lancé (erreur)",
}
# Limite déclarant tout un axe non applicable, ex. « Axe accessibilité non applicable : ... ».
AXIS_NOT_APPLICABLE = re.compile(r"^\s*axe\b[^:]*\bnon applicable", re.IGNORECASE)
CODE_LANGUAGES = {".js": "js", ".mjs": "js", ".cjs": "js", ".ts": "ts", ".jsx": "jsx", ".tsx": "tsx",
                  ".html": "html", ".htm": "html", ".ejs": "html", ".css": "css", ".json": "json",
                  ".py": "python", ".yml": "yaml", ".yaml": "yaml", ".sh": "bash"}
EXCLUDED_EXAMPLES = 3  # exemples de fichiers montrés par raison d'exclusion dans audit.md


# --- Sûreté de l'écriture -----------------------------------------------------

def check_output(output: Path, reports_root: Path = REPORTS_ROOT) -> Path:
    """Vérifie que le dossier de sortie est un sous-dossier de reports/ (constitution, article 6).

    Refuse (ValueError) un dossier hors de reports/, reports/ lui-même, ou un dossier
    de rapports situé dans targets/. Renvoie le chemin résolu.
    """
    racine = Path(reports_root).resolve()
    if racine.is_relative_to(TARGETS_ROOT.resolve()):
        raise ValueError("le reporter n'écrit jamais dans targets/")
    sortie = Path(output).resolve()
    if sortie == racine or not sortie.is_relative_to(racine):
        raise ValueError("le reporter n'écrit que dans un sous-dossier de reports/")
    return sortie


def write_atomic(path: Path, text: str) -> None:
    """Écrit d'abord un fichier .tmp puis le renomme : un rapport n'est jamais à moitié écrit."""
    temporaire = path.with_name(path.name + ".tmp")
    temporaire.write_text(text, encoding="utf-8", newline="\n")
    os.replace(temporaire, path)


# --- Préparation des données --------------------------------------------------

def audited_commit(repo: Path, coverage: dict) -> str:
    """Renvoie le commit audité : celui fourni par coverage, sinon `git rev-parse HEAD` du dépôt.

    git est lancé avec une liste d'arguments et core.fsmonitor=false (aucun programme
    du dépôt n'est exécuté), et seulement si le dossier est bien la racine d'un dépôt git.
    """
    if coverage.get("commit"):
        return str(coverage["commit"])
    git = ["git", "-c", "core.fsmonitor=false", "-C", str(repo)]
    try:
        racine = subprocess.run(git + ["rev-parse", "--show-toplevel"],
                                capture_output=True, timeout=30, check=True)
        if Path(racine.stdout.decode("utf-8", "replace").strip()).resolve() != Path(repo).resolve():
            return "inconnu (dossier hors dépôt git)"
        head = subprocess.run(git + ["rev-parse", "HEAD"], capture_output=True, timeout=30, check=True)
        return head.stdout.decode("utf-8", "replace").strip()
    except (OSError, subprocess.SubprocessError):
        return "inconnu (git indisponible ou dépôt sans commit)"


def sort_key(finding: dict) -> tuple:
    """Ordre du rapport : confirmés puis suspectés, puis sévérité, axe, fichier et ligne."""
    severite = finding.get("severity")
    axe = finding.get("axis")
    return (
        0 if finding.get("status") == "confirmed" else 1,
        SEVERITIES.index(severite) if severite in SEVERITIES else len(SEVERITIES),
        AXES.index(axe) if axe in AXES else len(AXES),
        str(finding.get("file") or ""),
        finding.get("line_start") or 0,
    )


def axis_summary(axis: str, coverage: dict, findings: list) -> dict:
    """Résume un axe : statut, fichiers analysés, limites, erreurs, raison de non-applicabilité, comptes."""
    propres = [f for f in findings if f.get("axis") == axis]
    comptes = {"confirmed": sum(f.get("status") == "confirmed" for f in propres),
               "suspected": sum(f.get("status") == "suspected" for f in propres)}
    axes = coverage.get("axes") or {}
    if axis not in axes:
        return {"status": "not_run", "analyzed_files": [], "limitations": [],
                "errors": [f"Axe {AXIS_LABELS[axis]} non lancé : aucun résultat transmis au reporter."],
                "not_applicable": None, "findings": comptes}

    donnees = axes[axis] or {}
    limites = [str(l) for l in donnees.get("limitations") or []]
    erreurs = [str(e) for e in donnees.get("errors") or []]
    raison = donnees.get("not_applicable")
    if not raison:
        raison = next((l for l in limites if AXIS_NOT_APPLICABLE.match(l)), None)
        if raison:
            limites.remove(raison)  # affichée dans « Non-applicabilité », pas deux fois

    if erreurs:
        statut = "partial" if propres else "error"
    elif raison:
        statut = "not_applicable"
    else:
        statut = "analyzed"
    return {"status": statut, "analyzed_files": list(donnees.get("analyzed_files") or []),
            "limitations": limites, "errors": erreurs, "not_applicable": raison, "findings": comptes}


def severity_counts(findings: list) -> dict:
    """Compte les findings par sévérité et par axe, en séparant confirmés et suspectés."""
    comptes = {s: {a: {"confirmed": 0, "suspected": 0} for a in AXES} for s in SEVERITIES}
    for f in findings:
        if f.get("severity") in SEVERITIES and f.get("axis") in AXES and f.get("status") in ("confirmed", "suspected"):
            comptes[f["severity"]][f["axis"]][f["status"]] += 1
    return comptes


def rejected_by_reason(rejected: list) -> dict:
    """Compte les findings rejetés par le validator, par motif."""
    motifs = Counter(str(r.get("reason") or "motif non précisé") if isinstance(r, dict) else str(r)
                     for r in rejected)
    return dict(motifs.most_common())


# --- Fiches et plan d'amélioration (présentation uniquement, aucun appel au modèle) ----------

KNOWLEDGE_ROOT = PROJECT_ROOT / "knowledge"
FICHE_FIELDS = ("pourquoi", "qui_est_touche", "etapes_correction", "exemple_avant", "exemple_apres", "effort")
EFFORTS = ("faible", "moyen", "élevé")
STATUS_FR = {"confirmed": "confirmé", "suspected": "suspecté"}
# Code de secours : utilisé quand aucun catalogue ne décrit la règle d'un constat.
DEFAULT_WHO = {
    "security": "Les utilisateurs du service et l'organisation qui l'exploite.",
    "accessibility": "Les personnes en situation de handicap (lecteur d'écran, navigation au clavier, basse vision).",
    "green-it": "Tous les visiteurs (temps de chargement, données mobiles) et l'empreinte environnementale du service.",
}
HORIZONS = (
    ("now", "Tout de suite", "problèmes critiques, et majeurs à effort faible"),
    ("week", "Cette semaine", "autres problèmes majeurs"),
    ("later", "Plus tard", "problèmes mineurs"),
)


def load_guidance(root: Path = KNOWLEDGE_ROOT) -> dict:
    """Charge les fiches des catalogues : par titre de règle, et par identifiant de référence (CWE)."""
    def champs(entree: dict) -> dict:
        return {k: entree[k] for k in FICHE_FIELDS if entree.get(k)}

    par_titre, par_ref = {}, {}
    for nom in ("accessibility.json", "green-it.json", "security-fiches.json"):
        try:
            donnees = json.loads((root / nom).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for regle in (donnees.get("rules") or []) if isinstance(donnees, dict) else []:
            if isinstance(regle, dict) and regle.get("title") and champs(regle):
                par_titre[regle["title"]] = champs(regle)
    try:
        securite = json.loads((root / "security.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        securite = []
    for entree in securite if isinstance(securite, list) else []:
        if isinstance(entree, dict) and entree.get("id") and champs(entree):
            par_ref[entree["id"]] = champs(entree)
    return {"title": par_titre, "ref": par_ref}


def build_fiche(finding: dict, guidance: dict) -> dict:
    """Fiche d'un constat : explication et correction tirées du catalogue, sinon du constat lui-même."""
    reference = finding.get("reference") if isinstance(finding.get("reference"), dict) else {}
    g = guidance["title"].get(finding.get("title")) or guidance["ref"].get(reference.get("id")) or {}
    etapes = [str(e) for e in g.get("etapes_correction") or [] if e]
    return {
        "pourquoi": str(g.get("pourquoi") or finding.get("impact") or "Non précisé."),
        "impact": str(finding.get("impact") or ""),
        "qui": str(g.get("qui_est_touche") or DEFAULT_WHO.get(finding.get("axis"), "Non précisé.")),
        "etapes": etapes or [str(finding.get("recommendation") or "Voir la référence.")],
        "recommandation": str(finding.get("recommendation") or ""),
        "avant": g.get("exemple_avant"),
        "apres": g.get("exemple_apres"),
        "effort": g.get("effort") if g.get("effort") in EFFORTS else "non estimé",
        "source": "catalogue" if g else "code de secours",
    }


def horizon(severity: str, effort: str) -> str:
    """Tout de suite : critiques, et majeures à effort faible ; Cette semaine : autres majeures ; Plus tard : mineures."""
    if severity == "critical" or (severity == "major" and effort == "faible"):
        return "now"
    return "week" if severity == "major" else "later"


def risk_level(findings: list) -> dict:
    """Niveau de risque déduit des seuls constats CONFIRMÉS, par une règle explicite (aucun score inventé)."""
    confirmes = [f for f in findings if f.get("status") == "confirmed"]
    if any(f.get("severity") == "critical" for f in confirmes):
        return {"level": "critical", "label": "Élevé", "rule": "au moins un problème critique confirmé"}
    if any(f.get("severity") == "major" for f in confirmes):
        return {"level": "major", "label": "Modéré", "rule": "au moins un problème majeur confirmé, aucun critique"}
    if confirmes:
        return {"level": "minor", "label": "Faible", "rule": "uniquement des problèmes mineurs confirmés"}
    return {"level": "none", "label": "Non établi", "rule": "aucun problème confirmé sur les axes analysés"}


def improvement_plan(findings: list, guidance: dict | None = None) -> list[dict]:
    """Plan d'amélioration : constats regroupés par règle (axe + titre), placés dans un des trois horizons.

    La sévérité d'un groupe est celle de son constat le plus grave ; l'effort vient du catalogue.
    Tout le contenu vient des findings validés et des catalogues : rien n'est inventé.
    """
    guidance = guidance or {"title": {}, "ref": {}}
    groupes: dict[tuple, list] = {}
    for f in findings:
        groupes.setdefault((f.get("axis"), f.get("title")), []).append(f)
    plan = []
    for (axe, titre), membres in groupes.items():
        membres = sorted(membres, key=sort_key)
        tete = membres[0]
        severite = tete.get("severity") if tete.get("severity") in SEVERITIES else "minor"
        fiche = build_fiche(tete, guidance)
        par_fichier = Counter(str(m.get("file")) for m in membres)
        fichiers = ", ".join(f"{nom} ({n})" if n > 1 else nom for nom, n in par_fichier.most_common(4))
        if len(par_fichier) > 4:
            fichiers += f" et {len(par_fichier) - 4} autre(s) fichier(s)"
        plan.append({
            "horizon": horizon(severite, fiche["effort"]), "severity": severite, "axis": axe, "title": titre,
            "count": len(membres), "confirmed": sum(m.get("status") == "confirmed" for m in membres),
            "suspected": sum(m.get("status") != "confirmed" for m in membres),
            "label": f"{len(membres)} × {titre}", "files": fichiers, "effort": fiche["effort"],
            "pourquoi": fiche["pourquoi"], "etapes": fiche["etapes"], "reference": tete.get("reference"),
            "ids": [m.get("id") for m in membres if m.get("id")],
        })
    ordre = [h[0] for h in HORIZONS]
    plan.sort(key=lambda g: (ordre.index(g["horizon"]), SEVERITIES.index(g["severity"]), -g["confirmed"],
                             -g["count"], AXES.index(g["axis"]) if g["axis"] in AXES else len(AXES)))
    return plan


def executive_summary(findings: list, axes: dict, plan: list) -> list[str]:
    """Résumé exécutif en 5 lignes au plus : état global, 3 risques principaux, première action (texte brut)."""
    risque = risk_level(findings)
    comptes = Counter(f.get("severity") for f in findings)
    confirmes = sum(f.get("status") == "confirmed" for f in findings)
    analyses = sum(axes[a]["status"] == "analyzed" for a in AXES)
    lignes = [f"État global : risque {risque['label'].lower()} ({risque['rule']}). {len(findings)} problème(s) "
              f"détecté(s), dont {confirmes} confirmé(s) : {comptes['critical']} critique(s), {comptes['major']} "
              f"majeur(s), {comptes['minor']} mineur(s) ; {analyses} axe(s) sur 3 analysé(s) sans erreur."]
    for n, g in enumerate(plan[:3], start=1):
        lignes.append(f"Risque n°{n} : {g['label']} ({AXIS_LABELS.get(g['axis'], g['axis'])}, "
                      f"{SEVERITY_LABELS[g['severity']].lower()}). {g['pourquoi']}")
    if plan:
        lignes.append(f"Première action : {plan[0]['etapes'][0]} (concerne : {plan[0]['files']}).")
    else:
        lignes.append("Première action : aucune correction requise sur les axes analysés ; voir les limites "
                      "de couverture en fin de rapport.")
    return lignes


def excluded_by_reason(excluded: list) -> dict:
    """Regroupe les fichiers non analysés par raison : {raison: [fichiers]}."""
    groupes: dict[str, list[str]] = {}
    for item in excluded:
        if isinstance(item, dict):
            fichier = str(item.get("file") or item.get("path") or "?")
            raison = str(item.get("reason") or "raison non précisée")
        else:
            fichier, raison = str(item), "raison non précisée"
        groupes.setdefault(raison, []).append(fichier)
    return groupes


# --- Mise en forme Markdown ---------------------------------------------------

MD_SPECIAL = re.compile(r"([\\`*_\[\]|])")


def md_text(value) -> str:
    """Texte sûr dans le Markdown : sur une ligne, HTML neutralisé, caractères Markdown échappés.

    Le contenu vient en partie du dépôt audité (donnée non fiable) : il ne doit
    ni injecter de HTML ou de lien, ni casser un tableau.
    """
    texte = " ".join(str(value if value is not None else "").split())
    texte = texte.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return MD_SPECIAL.sub(r"\\\1", texte)


def md_code(text: str, file: str | None = None) -> str:
    """Bloc de code dont la clôture est plus longue que toute suite de ` du texte."""
    texte = str(text).rstrip("\n")
    plus_longue = max((len(m) for m in re.findall(r"`+", texte)), default=0)
    cloture = "`" * max(3, plus_longue + 1)
    langage = CODE_LANGUAGES.get(Path(file).suffix.lower(), "") if file else ""
    return f"{cloture}{langage}\n{texte}\n{cloture}"


def md_reference(reference) -> str:
    """Lien vers la référence officielle, ou mention explicite de son absence."""
    if not isinstance(reference, dict) or not reference.get("id"):
        return "aucune référence vérifiée"
    url = str(reference.get("url") or "")
    if re.fullmatch(r"https://[^\s()<>]+", url):
        return f"[{md_text(reference['id'])}]({url})"
    return md_text(reference["id"])


def md_location(finding: dict) -> str:
    """« fichier, ligne N », « fichier, lignes N–M » ou « fichier (fichier entier) »."""
    fichier = md_text(finding.get("file"))
    debut, fin = finding.get("line_start"), finding.get("line_end")
    if debut is None:
        return f"{fichier} (fichier entier)"
    if fin is not None and fin != debut:
        return f"{fichier}, lignes {debut}–{fin}"
    return f"{fichier}, ligne {debut}"


def md_fiche(numero: int, finding: dict, fiche: dict) -> str:
    """Fiche Markdown d'un constat : Problème, Pourquoi, Qui est touché, Où, Comment corriger,
    Référence, Effort, Statut."""
    identifiant = finding.get("id") or str(numero)
    axe = AXIS_LABELS.get(finding.get("axis"), md_text(finding.get("axis")))
    severite = SEVERITY_LABELS.get(finding.get("severity"), md_text(finding.get("severity")))
    confiance = CONFIDENCE_LABELS.get(finding.get("confidence"), md_text(finding.get("confidence")))
    pourquoi = md_text(fiche["pourquoi"])
    if fiche["impact"] and fiche["impact"] != fiche["pourquoi"]:
        pourquoi += f" Conséquence : {md_text(fiche['impact'])}"
    lignes = [
        f"### {md_text(identifiant)} · {severite} · {axe} : {md_text(finding.get('title'))}",
        "",
        f"- **Problème** : {md_text(finding.get('description'))}",
        f"- **Pourquoi c'est important** : {pourquoi}",
        f"- **Qui est touché** : {md_text(fiche['qui'])}",
        f"- **Où** : {md_location(finding)}",
        "",
        "Extrait (secrets masqués) :",
        "",
        md_code(finding.get("evidence") or "", finding.get("file")),
        "",
        "**Comment corriger** :",
        "",
    ]
    lignes += [f"{n}. {md_text(etape)}" for n, etape in enumerate(fiche["etapes"], start=1)]
    if fiche["avant"] and fiche["apres"]:
        lignes += ["", "Avant :", "", md_code(fiche["avant"], finding.get("file")),
                   "", "Après :", "", md_code(fiche["apres"], finding.get("file"))]
    if finding.get("suggested_fix"):
        lignes += ["", "Correction proposée pour ce constat (suggested_fix) :", "",
                   md_code(finding["suggested_fix"], finding.get("file"))]
    lignes += [
        "",
        f"- **Référence** : {md_reference(finding.get('reference'))}",
        f"- **Effort** : {md_text(fiche['effort'])}",
        f"- **Statut** : {STATUS_FR.get(finding.get('status'), md_text(finding.get('status')))} "
        f"(sévérité {severite.lower()}, confiance {confiance}, détecté par "
        f"{md_text(', '.join(map(str, finding.get('detected_by') or [])) or 'non précisé')})",
    ]
    return "\n".join(lignes)


def md_findings_section(titre: str, findings: list, fiches: dict, vide: str) -> list[str]:
    """Section « Problèmes confirmés » ou « Problèmes suspectés » : une fiche par constat."""
    lignes = [f"## {titre} ({len(findings)})", ""]
    if not findings:
        return lignes + [vide, ""]
    for numero, finding in findings:
        lignes += [md_fiche(numero, finding, fiches[numero]), ""]
    return lignes


def md_plan(plan: list) -> list[str]:
    """Plan d'amélioration : tableau en 3 colonnes, puis le détail de chaque groupe par horizon."""
    md = ["## Plan d'amélioration", "",
          "Constats regroupés par règle. **Tout de suite** : critiques, et majeurs à effort faible ; "
          "**Cette semaine** : autres majeurs ; **Plus tard** : mineurs. Corriger une règle traite toutes "
          "ses occurrences.", ""]
    if not plan:
        return md + ["Aucune correction à planifier sur les axes analysés.", ""]
    colonnes = [[g for g in plan if g["horizon"] == h[0]] for h in HORIZONS]
    md += ["| " + " | ".join(f"{h[1]} ({len(c)})" for h, c in zip(HORIZONS, colonnes)) + " |",
           "|---|---|---|"]
    for i in range(max(len(c) for c in colonnes)):
        cases = [f"{md_text(c[i]['label'])} (effort {c[i]['effort']})" if i < len(c) else "" for c in colonnes]
        md.append("| " + " | ".join(cases) + " |")
    md.append("")
    for (code, libelle, explication), groupe in zip(HORIZONS, colonnes):
        if not groupe:
            continue
        md += [f"### {libelle} ({explication})", ""]
        for g in groupe:
            md += [f"#### {md_text(g['label'])} ({AXIS_LABELS.get(g['axis'], md_text(g['axis']))}, "
                   f"{SEVERITY_LABELS[g['severity']].lower()})", "",
                   f"- **Où** : {md_text(g['files'])}",
                   f"- **Pourquoi** : {md_text(g['pourquoi'])}",
                   f"- **Effort** : {md_text(g['effort'])} · **Référence** : {md_reference(g['reference'])}",
                   f"- **Constats** : {md_text(', '.join(g['ids'])) or 'non numérotés'} "
                   f"({g['confirmed']} confirmé(s), {g['suspected']} suspecté(s) à vérifier d'abord)",
                   "- **Étapes** :"]
            md += [f"  {n}. {md_text(e)}" for n, e in enumerate(g["etapes"], start=1)] + [""]
    return md


def build_markdown(meta: dict, axes: dict, findings: list, coverage: dict,
                   guidance: dict | None = None) -> str:
    """Assemble audit.md : résumé exécutif, synthèse, plan d'amélioration, fiches des constats,
    puis couverture, non-applicabilité, limites, erreurs, contrôle des preuves et fichiers non analysés."""
    guidance = guidance if guidance is not None else load_guidance()
    numerotes = list(enumerate(findings, start=1))
    fiches = {n: build_fiche(f, guidance) for n, f in numerotes}
    confirmes = [(n, f) for n, f in numerotes if f.get("status") == "confirmed"]
    suspectes = [(n, f) for n, f in numerotes if f.get("status") != "confirmed"]
    axes_en_erreur = [a for a in AXES if axes[a]["status"] in ("error", "partial", "not_run")]
    erreurs_globales = [str(e) for e in coverage.get("errors") or []]
    plan = improvement_plan(findings, guidance)

    md = [
        f"# Rapport d'audit AuditAI : {md_text(meta['repo'])}",
        "",
        f"- **Dépôt audité** : {md_text(meta['repo'])}",
        f"- **Commit audité** : {md_text(meta['commit'])}",
        f"- **Date du rapport** : {meta['generated_at']}",
        f"- **Modèle** : {md_text(meta['model'])} (local, via Ollama)",
        f"- **Outils** : {md_text(', '.join(meta['tools']) or 'non renseignés')}",
        f"- **Tableau de bord** : `dashboard.html` (même dossier)",
        "",
        "Ce rapport est généré par le reporter Python à partir des seuls résultats validés et des catalogues "
        "`knowledge/` : le modèle ne rédige aucune partie du rapport.",
        "",
        "## Résumé exécutif",
        "",
    ]
    md += [f"{n}. {md_text(l)}" for n, l in enumerate(executive_summary(findings, axes, plan), start=1)] + [""]
    if axes_en_erreur or erreurs_globales:
        noms = ", ".join(AXIS_LABELS[a] for a in axes_en_erreur) or "orchestration"
        md += [f"> **Attention** : erreur(s) pendant l'audit ({noms}). Des problèmes peuvent ne pas "
               "avoir été détectés : voir la section « Erreurs ».", ""]

    # Synthèse par sévérité (confirmés + suspectés).
    comptes = severity_counts(findings)
    risque = risk_level(findings)
    md += ["## Synthèse", "",
           f"**{len(confirmes)} problème(s) confirmé(s)** et **{len(suspectes)} suspecté(s)**. "
           f"**Niveau de risque : {risque['label']}** (règle : Élevé si au moins un critique confirmé, Modéré si "
           "au moins un majeur confirmé, Faible si uniquement des mineurs confirmés). "
           "Chaque case donne : confirmés + suspectés.", "",
           "| Sévérité | " + " | ".join(AXIS_LABELS[a] for a in AXES) + " | Total |",
           "|---|" + "---:|" * (len(AXES) + 1)]
    for s in SEVERITIES:
        cases = [f"{comptes[s][a]['confirmed']} + {comptes[s][a]['suspected']}" for a in AXES]
        total_c = sum(comptes[s][a]["confirmed"] for a in AXES)
        total_s = sum(comptes[s][a]["suspected"] for a in AXES)
        md.append(f"| {SEVERITY_LABELS[s]} | " + " | ".join(cases) + f" | {total_c} + {total_s} |")
    md.append("")

    md += md_plan(plan)
    md += md_findings_section("Problèmes confirmés", confirmes, fiches,
                              "Aucun problème confirmé sur les axes analysés.")
    md += md_findings_section("Problèmes suspectés", suspectes, fiches,
                              "Aucun problème suspecté.")

    # Fin de rapport : couverture et limites.
    md += ["## Couverture par axe", "",
           "| Axe | Statut | Fichiers analysés | Confirmés | Suspectés | Erreurs |",
           "|---|---|---:|---:|---:|---:|"]
    for a in AXES:
        r = axes[a]
        md.append(f"| {AXIS_LABELS[a]} | {STATUS_LABELS[r['status']]} | {len(r['analyzed_files'])} | "
                  f"{r['findings']['confirmed']} | {r['findings']['suspected']} | {len(r['errors'])} |")
    md.append("")

    md += ["## Non-applicabilité", ""]
    non_applicables = [a for a in AXES if axes[a]["not_applicable"]]
    if non_applicables:
        md += [f"- **{AXIS_LABELS[a]}** : {md_text(axes[a]['not_applicable'])}" for a in non_applicables]
    else:
        md.append("Les trois axes sont applicables à ce dépôt.")
    md.append("")

    md += ["## Limites", ""]
    limites_globales = [str(l) for l in coverage.get("limitations") or []]
    if not limites_globales and not any(axes[a]["limitations"] for a in AXES):
        md += ["Aucune limite déclarée par les agents.", ""]
    for a in AXES:
        if axes[a]["limitations"]:
            md += [f"### {AXIS_LABELS[a]}", ""] + [f"- {md_text(l)}" for l in axes[a]["limitations"]] + [""]
    if limites_globales:
        md += ["### Général", ""] + [f"- {md_text(l)}" for l in limites_globales] + [""]

    md += ["## Erreurs", ""]
    if not axes_en_erreur and not erreurs_globales:
        md += ["Aucune erreur pendant l'audit.", ""]
    else:
        md += ["Une erreur n'est pas une absence de problème : un axe en erreur peut contenir "
               "des problèmes non détectés.", ""]
        for a in AXES:
            if axes[a]["errors"]:
                md += [f"### {AXIS_LABELS[a]}", ""] + [f"- {md_text(e)}" for e in axes[a]["errors"]] + [""]
        if erreurs_globales:
            md += ["### Orchestration", ""] + [f"- {md_text(e)}" for e in erreurs_globales] + [""]

    md += ["## Contrôle des preuves", ""]
    rejetes = coverage.get("rejected")
    if rejetes is None:
        md += ["Le validator n'a transmis aucune information sur les findings rejetés.", ""]
    elif not rejetes:
        md += ["Aucun finding rejeté par le validator.", ""]
    else:
        md += [f"{len(rejetes)} finding(s) rejeté(s) par le validator, non repris dans ce rapport :", "",
               "| Motif | Nombre |", "|---|---:|"]
        md += [f"| {md_text(motif)} | {n} |" for motif, n in rejected_by_reason(rejetes).items()] + [""]

    exclus = coverage.get("excluded") or []
    md += ["## Fichiers non analysés", ""]
    if not exclus:
        md += ["Aucun fichier exclu de l'analyse n'a été signalé.", ""]
    else:
        md += [f"{len(exclus)} fichier(s) non analysé(s). Liste complète dans coverage.json.", "",
               "| Raison | Nombre | Exemples |", "|---|---:|---|"]
        for raison, fichiers in excluded_by_reason(exclus).items():
            exemples = ", ".join(md_text(f) for f in fichiers[:EXCLUDED_EXAMPLES])
            md.append(f"| {md_text(raison)} | {len(fichiers)} | {exemples} |")
        md.append("")

    return "\n".join(md).rstrip("\n") + "\n"


# --- Point d'entrée -----------------------------------------------------------

def write_report(repo: Path, findings: list, coverage: dict, output: Path,
                 reports_root: Path = REPORTS_ROOT) -> None:
    """Écrit findings.json, coverage.json et audit.md dans le dossier de sortie.

    Paramètres :
        repo : chemin vers la racine du dépôt cible (pour le nom et le commit audités).
        findings : findings validés par validate().
        coverage : couverture par axe, limites, erreurs et non-applicabilité (format en tête du module).
        output : dossier de sortie, toujours sous reports/.
        reports_root : racine autorisée (reports/ ; modifiable pour les tests).

    Retourne :
        Rien. Les fichiers sont écrits uniquement dans reports/.

    Règles : mise en forme des seuls résultats validés, sans ajout du LLM ;
    secrets masqués (mask_data sur findings et coverage, avant toute écriture) ;
    sections Limites, Erreurs et Non-applicabilité toujours présentes.
    """
    sortie = check_output(output, reports_root)
    repo = Path(repo)

    # T18 : tout ce qui sort du reporter est masqué, même si les agents l'ont déjà fait.
    findings = sorted(mask_data(list(findings or [])), key=sort_key)
    coverage = mask_data(dict(coverage or {}))

    outils = {str(t) for t in coverage.get("tools") or []}
    outils |= {str(d) for f in findings for d in f.get("detected_by") or []}
    meta = {
        "repo": repo.resolve().name,
        "commit": audited_commit(repo, coverage),
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "model": str(coverage.get("model") or "non renseigné"),
        "tools": sorted(outils),
    }
    axes = {a: axis_summary(a, coverage, findings) for a in AXES}
    comptes = severity_counts(findings)
    risque = risk_level(findings)
    # Fiches (catalogues knowledge/, sinon code de secours) : masquées elles aussi avant toute écriture.
    guidance = mask_data(load_guidance())
    plan = mask_data(improvement_plan(findings, guidance))
    fiches = [mask_data(build_fiche(f, guidance)) for f in findings]
    resume = mask_data(executive_summary(findings, axes, plan))

    donnees_findings = {**meta, "total": len(findings), "findings": findings}
    donnees_coverage = {
        **coverage,
        **meta,
        "axes": axes,
        "risk": risque,
        "improvement_plan": plan,
        "counts": comptes,
        "rejected": coverage.get("rejected"),
        "rejected_by_reason": rejected_by_reason(coverage.get("rejected") or []),
        "excluded": coverage.get("excluded") or [],
        "limitations": coverage.get("limitations") or [],
        "errors": coverage.get("errors") or [],
    }

    sortie.mkdir(parents=True, exist_ok=True)
    write_atomic(sortie / "findings.json", json.dumps(donnees_findings, ensure_ascii=False, indent=2) + "\n")
    write_atomic(sortie / "coverage.json", json.dumps(donnees_coverage, ensure_ascii=False, indent=2) + "\n")
    write_atomic(sortie / "audit.md", build_markdown(meta, axes, findings, coverage, guidance))
    write_atomic(sortie / "dashboard.html",
                 build_dashboard(meta, findings, fiches, comptes, risque, plan, resume))
