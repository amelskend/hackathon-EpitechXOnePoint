"""Point d'entrée CLI d'AuditAI.

Usage : python main.py --repo targets/<depot> [--axis <axe>] [--llm] [--llm-max N]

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


def main(argv: list[str] | None = None) -> int:
    """Lance l'audit du dépôt passé avec --repo et écrit reports/<depot>/. Retourne le code de sortie."""
    parser = argparse.ArgumentParser(description="AuditAI : audit sécurité, accessibilité et Green IT d'un dépôt.")
    parser.add_argument("--repo", required=True, type=Path, help="dépôt cible, ex. targets/audit-00-echauffement")
    parser.add_argument("--axis", choices=AXES, action="append",
                        help="axe à lancer (répétable) ; par défaut les trois")
    parser.add_argument("--llm", action="store_true",
                        help=f"faire confirmer les constats d'accessibilité par {LLM_MODEL} (Ollama local)")
    parser.add_argument("--llm-max", type=int, default=5, help="nombre maximal de constats soumis au modèle")
    args = parser.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

    repo = args.repo.resolve()
    if not repo.is_dir():
        print(f"Erreur : dépôt introuvable : {args.repo}", file=sys.stderr)
        return 2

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
        "excluded": [],
        "rejected": rejetes,
        "limitations": [
            "Contrôle des preuves minimal : existence du fichier et des lignes citées ; l'extrait n'est pas "
            "recomparé au fichier par un validator complet.",
            "Les constats viennent d'outils déterministes Python ; seuls les constats d'accessibilité peuvent "
            "être soumis au modèle local (option --llm).",
        ],
        "errors": [],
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
