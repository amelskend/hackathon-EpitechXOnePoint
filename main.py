"""AuditAI : python main.py --repo targets/<depot>"""
import argparse
import sys
from pathlib import Path

from core.explorer import explore
from core.reporter import write_report
from core.runner import AXES, run_agent
from core.validator import validate

ROOT = Path(__file__).resolve().parent


def audit(repo: Path, axes: tuple, output: Path) -> dict:
    inventory = explore(repo)
    findings = []
    coverage = {"axes": {}, "skipped": inventory["skipped"],
                "limitations": [], "errors": list(inventory["errors"])}
    for axis in axes:
        try:
            result = run_agent(axis, repo, inventory)
        except Exception as exc:  # un agent en échec ne bloque pas les autres
            result = {"findings": [], "analyzed_files": [], "limitations": [],
                      "errors": [f"agent {axis} : {exc}"]}
        findings += result["findings"]
        coverage["axes"][axis] = result["analyzed_files"]
        coverage["limitations"] += result["limitations"]
        coverage["errors"] += result["errors"]
    write_report(repo, validate(repo, findings), coverage, output)
    return coverage


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit sécurité, accessibilité, Green IT")
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--axis", choices=AXES, help="limiter à un axe")
    parser.add_argument("--output", type=Path, help="défaut : reports/<depot>")
    args = parser.parse_args()

    repo = args.repo.resolve()
    if not repo.is_dir():
        parser.error(f"dépôt introuvable : {args.repo}")
    output = args.output or ROOT / "reports" / repo.name
    coverage = audit(repo, (args.axis,) if args.axis else AXES, output)
    print(f"Rapport : {output / 'audit.md'} ({len(coverage['errors'])} erreur(s))")
    return 1 if coverage["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
