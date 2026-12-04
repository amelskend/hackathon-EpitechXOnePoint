"""Point d'entrée CLI d'AuditAI.

Usage : python main.py --repo targets/<depot> [--axis <axe>] [--llm] [--llm-max N]
Entraînement (agent Ollama, branche dev) : python main.py --repo targets/<depot> --axis <axe> --version N

Enchaînement : outils déterministes des trois axes (tools/*_tools.py), contrôle
structurel des findings (fichier et lignes existants), puis write_report vers
reports/<depot>/. Un axe qui plante est noté dans ses errors sans bloquer les
autres (constitution, article 2). Seul le reporter écrit, uniquement dans reports/.
"""

from __future__ import annotations

import argparse
import importlib
import sys
import traceback
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from core.reporter import (AXES, AXIS_LABELS, REPORTS_ROOT, SEVERITIES,  # noqa: E402
                           sort_key, write_report)

LLM_MODEL = "qwen3.5:4b"
AXIS_MODULES = {
    "security": "tools.security_tools",
    "accessibility": "tools.accessibility_tools",
    "green-it": "tools.green_tools",
}
ID_PREFIX = {"security": "SEC", "accessibility": "A11Y", "green-it": "GREEN"}

# Axes dont l'outil lit le contenu des fichiers (Green IT ne fait que mesurer les tailles).
CONTENT_AXES = ("security", "accessibility")
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tif", ".tiff", ".webp", ".avif", ".svg", ".ico"}
DOC_EXTENSIONS = {".md", ".txt", ".rst", ".adoc"}
GENERATED_PARTS = {"dist", "build", "vendor", "coverage", ".next", "out"}


def exclusion_reason(relative: str, taille: int) -> str:
    """Raison pour laquelle un fichier n'est lu par aucun outil de contenu."""
    from tools.repo_files import LOCKFILES, MAX_TEXT_SIZE
    chemin = Path(relative)
    extension = chemin.suffix.lower()
    if GENERATED_PARTS & set(chemin.parts[:-1]) or ".min." in chemin.name:
        return "fichier généré ou minifié, non analysé"
    if chemin.name in LOCKFILES:
        return "lockfile : versions des dépendances non vérifiées (OSV non branché)"
    if extension in IMAGE_EXTENSIONS:
        return "image : poids mesuré par Green IT, contenu non analysé"
    if taille > MAX_TEXT_SIZE:
        return "fichier de plus de 1 Mo, contenu non analysé"
    if extension in DOC_EXTENSIONS:
        return "documentation, non analysée"
    return f"type « {extension or chemin.name} » couvert par aucun outil de contenu"


def excluded_files(repo: Path, reponses: dict) -> list[dict]:
    """Fichiers versionnés (hors node_modules/.git) lus par aucun outil de contenu, avec la raison.

    Sans cette liste, le rapport afficherait « aucun fichier exclu » alors que des fichiers
    n'ont été ni analysés en sécurité ni en accessibilité (constitution, article 2).
    """
    if not any(axe in reponses for axe in CONTENT_AXES):
        return []
    from tools.repo_files import is_safe, list_files
    lus = {f for axe in CONTENT_AXES for f in (reponses.get(axe) or {}).get("analyzed_files", [])}
    exclus = []
    for relative in list_files(repo)["files"]:
        if relative in lus or not is_safe(repo, relative):
            continue
        exclus.append({"file": relative, "reason": exclusion_reason(relative, (repo / relative).stat().st_size)})
    return exclus


def run_axis(axis: str, repo: Path, use_llm: bool, llm_max: int) -> dict:
    """Lance l'outil d'un axe et renvoie un agent_response ; une exception devient une erreur de l'axe."""
    try:
        module = importlib.import_module(AXIS_MODULES[axis])
        if axis == "accessibility":
            reponse = module.analyze_repo(repo, use_llm=use_llm, llm_max=llm_max)
        else:
            reponse = module.analyze_repo(repo)
        if not isinstance(reponse, dict):
            raise TypeError("réponse d'agent qui n'est pas un objet JSON")
    except Exception as exc:
        derniere = traceback.extract_tb(exc.__traceback__)[-1] if exc.__traceback__ else None
        ou = f" ({Path(derniere.filename).name}:{derniere.lineno})" if derniere else ""
        return {"findings": [], "analyzed_files": [], "limitations": [],
                "errors": [f"Axe {AXIS_LABELS[axis]} interrompu : {exc.__class__.__name__}: {exc}{ou}"]}
    return {
        "findings": [f for f in reponse.get("findings") or [] if isinstance(f, dict)],
        "analyzed_files": list(reponse.get("analyzed_files") or []),
        "limitations": list(reponse.get("limitations") or []),
        "errors": list(reponse.get("errors") or []),
    }


def check_finding(repo: Path, finding: dict, cache: dict) -> str | None:
    """Contrôle structurel minimal : renvoie le motif de rejet, ou None si le finding est recevable."""
    if finding.get("severity") not in SEVERITIES or finding.get("status") not in ("confirmed", "suspected"):
        return "champ obligatoire invalide"
    fichier = str(finding.get("file") or "")
    if not fichier or Path(fichier).is_absolute() or ".." in Path(fichier).parts:
        return "chemin invalide"
    chemin = (repo / fichier).resolve()
    if not chemin.is_relative_to(repo) or not chemin.exists():
        return "fichier inexistant"
    debut, fin = finding.get("line_start"), finding.get("line_end")
    if debut is None:
        return None
    if not chemin.is_file():
        return "ligne inexistante"
    if fichier not in cache:
        cache[fichier] = chemin.read_bytes().count(b"\n") + 1
    if not isinstance(debut, int) or debut < 1 or debut > cache[fichier]:
        return "ligne inexistante"
    if fin is not None and (not isinstance(fin, int) or fin < debut or fin > cache[fichier]):
        return "plage de lignes invalide"
    return None


# --- Mode entraînement (branche dev) : agent Ollama via core.runner, versions <axe>-vN ---------

def training_messages(coverage: dict) -> tuple[list, list]:
    """Toutes les erreurs et limites, globales puis par axe."""
    blocs = [coverage, *coverage["axes"].values()]
    return ([m for b in blocs for m in b["errors"]], [m for b in blocs for m in b["limitations"]])


def training_render(titre: str, findings: list, coverage: dict) -> str:
    lignes = [f"# {titre}", "", "Rapport provisoire : findings non vérifiés.", ""]
    for f in findings:
        lignes += [f"## [{f['axis']}] [{f['severity']}] {f['title']}",
                   f"- Fichier : {f['file']}, ligne {f['line_start']}",
                   f"- Problème : {f['description']}",
                   f"- Correction : {f['recommendation']}", ""]
    lignes += ["## Erreurs et limites", ""]
    erreurs, limites = training_messages(coverage)
    lignes += [f"- {m}" for m in erreurs + limites]
    return "\n".join(lignes) + "\n"


def version_paths(repo_name: str, axis: str, version: int) -> tuple[Path, Path]:
    nom = f"{axis}-v{version}"
    return (REPORTS_ROOT / repo_name / f"{nom}.json",
            PROJECT_ROOT / "traces" / "training" / repo_name / f"{nom}.md")


def run_training_version(repo: Path, axis: str, version: int) -> int:
    """Lance l'agent d'un axe (core.runner) et écrit <axe>-vN.json et sa trace, sans jamais écraser."""
    import json
    from core import validator
    from core.explorer import explore
    from core.masking import mask_data
    from core.runner import MODEL, run_agent

    chemins = version_paths(repo.name, axis, version)
    existants = [str(p) for p in chemins if p.exists()]
    if existants:  # vérifié avant l'audit pour ne pas perdre de temps
        print("Erreur : version déjà existante : " + ", ".join(existants), file=sys.stderr)
        return 2
    inventaire = explore(repo)
    coverage = {"model": MODEL, "tools": ["python"], "axes": {},
                "excluded": [{"file": s["path"], "reason": s["reason"]} for s in inventaire["skipped"]],
                "limitations": ["OpenCode non utilisé (trop lent) : appel direct à Ollama en local"],
                "errors": list(inventaire["errors"])}
    resultat = run_agent(axis, repo, inventaire)
    findings = resultat["findings"]
    if axis == "green-it":
        from tools.green_tools import measure
        findings = measure(repo, inventaire) + findings  # mesures réelles
    if axis == "security":
        for finding in findings:
            finding["evidence"] = "(masquée)"
    coverage["axes"][axis] = {k: resultat[k] for k in ("analyzed_files", "limitations", "errors")}
    try:
        findings = validator.validate(repo, findings)
    except (AttributeError, NotImplementedError):
        coverage["limitations"].append("Validation des preuves non disponible : findings non vérifiés")

    findings, coverage = mask_data(findings), mask_data(coverage)
    titre = f"Audit de {repo.name} : {axis} v{version}"
    contenus = (json.dumps(findings, indent=2, ensure_ascii=False), training_render(titre, findings, coverage))
    for chemin, texte in zip(chemins, contenus):
        chemin.parent.mkdir(parents=True, exist_ok=True)
        with chemin.open("x", encoding="utf-8") as flux:  # "x" : n'écrase jamais
            flux.write(texte)
    print(f"Terminé : {chemins[0]} et {chemins[1]} "
          f"({len(findings)} findings, {len(training_messages(coverage)[0])} erreurs)")
    return 0


def main(argv: list[str] | None = None) -> int:
    """Lance l'audit du dépôt passé avec --repo et écrit reports/<depot>/. Retourne le code de sortie."""
    parser = argparse.ArgumentParser(description="AuditAI : audit sécurité, accessibilité et Green IT d'un dépôt.")
    parser.add_argument("--repo", required=True, type=Path, help="dépôt cible, ex. targets/audit-00-echauffement")
    parser.add_argument("--axis", choices=AXES, action="append",
                        help="axe à lancer (répétable) ; par défaut les trois")
    parser.add_argument("--llm", action="store_true",
                        help=f"faire confirmer les constats d'accessibilité par {LLM_MODEL} (Ollama local)")
    parser.add_argument("--llm-max", type=int, default=5, help="nombre maximal de constats soumis au modèle")
    parser.add_argument("--version", type=int,
                        help="entraînement : agent Ollama sur un seul axe, écrit <axe>-vN (demande un seul --axis)")
    args = parser.parse_args(argv)
    if args.version is not None and (args.version < 1 or not args.axis or len(args.axis) != 1):
        parser.error("--version demande un numéro >= 1 et un seul --axis")
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

    repo = args.repo.resolve()
    if not repo.is_dir():
        print(f"Erreur : dépôt introuvable : {args.repo}", file=sys.stderr)
        return 2
    if args.version is not None:
        return run_training_version(repo, args.axis[0], args.version)

    axes = args.axis or list(AXES)
    reponses = {}
    for axe in axes:
        print(f"[AuditAI] Axe {AXIS_LABELS[axe]}...", flush=True)
        reponses[axe] = run_axis(axe, repo, args.llm, args.llm_max)

    # Contrôle structurel, déduplication et identifiants.
    findings, rejetes, cle_vues, cache = [], [], set(), {}
    for axe, reponse in reponses.items():
        for f in reponse["findings"]:
            f.setdefault("axis", axe)
            motif = check_finding(repo, f, cache)
            if motif:
                rejetes.append({"axis": axe, "file": f.get("file"), "line_start": f.get("line_start"),
                                "title": f.get("title"), "reason": motif})
                continue
            # La description fait partie de la clé : deux problèmes distincts d'une même règle
            # peuvent porter sur la même ligne (ex. placeholder seul et champ obligatoire sans required).
            cle = (f["axis"], f.get("file"), f.get("line_start"), f.get("title"), f.get("description"))
            if cle in cle_vues:
                continue
            cle_vues.add(cle)
            findings.append(f)
    findings.sort(key=sort_key)
    compteurs = {}
    for f in findings:
        prefixe = ID_PREFIX.get(f["axis"], "F")
        compteurs[prefixe] = compteurs.get(prefixe, 0) + 1
        f["id"] = f"{prefixe}-{compteurs[prefixe]:02d}"

    erreurs_globales = []
    try:
        exclus = excluded_files(repo, reponses)
    except Exception as exc:
        exclus = []
        erreurs_globales.append(f"Liste des fichiers non analysés indisponible : {exc.__class__.__name__}: {exc}")

    outils = ["python"]
    if "accessibility" in axes:
        outils.append("beautifulsoup4")
    if args.llm and "accessibility" in axes:
        outils.append(f"ollama {LLM_MODEL}")
    coverage = {
        "model": LLM_MODEL if args.llm else f"{LLM_MODEL}, non sollicité pendant cet audit (option --llm absente)",
        "tools": outils,
        "axes": {axe: {"analyzed_files": r["analyzed_files"], "limitations": r["limitations"],
                       "errors": r["errors"]} for axe, r in reponses.items()},
        "excluded": exclus,
        "rejected": rejetes,
        "limitations": [
            "Contrôle des preuves minimal : existence du fichier et des lignes citées ; l'extrait n'est pas "
            "recomparé au fichier par un validator complet.",
            "Les constats viennent d'outils déterministes Python ; seuls les constats d'accessibilité peuvent "
            "être soumis au modèle local (option --llm).",
        ],
        "errors": erreurs_globales,
    }

    sortie = REPORTS_ROOT / repo.name
    try:
        write_report(repo, findings, coverage, sortie)
    except Exception as exc:
        print(f"Erreur : écriture du rapport impossible : {exc.__class__.__name__}: {exc}", file=sys.stderr)
        return 1

    print(f"[AuditAI] Rapport écrit dans {sortie.relative_to(PROJECT_ROOT).as_posix()}/")
    for axe in axes:
        r = reponses[axe]
        propres = [f for f in findings if f["axis"] == axe]
        print(f"  - {AXIS_LABELS[axe]} : {len(propres)} constat(s), {len(r['analyzed_files'])} fichier(s) "
              f"analysé(s), {len(r['errors'])} erreur(s)")
    if rejetes:
        print(f"  - {len(rejetes)} constat(s) rejeté(s) par le contrôle des preuves")
    return 0


if __name__ == "__main__":
    sys.exit(main())
