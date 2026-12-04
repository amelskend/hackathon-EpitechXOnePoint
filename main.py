import argparse
import json
from pathlib import Path

from core import reporter, validator
from core.explorer import explore
from core.runner import AXES, run_agent

ROOT = Path(__file__).resolve().parent


def save(output, findings, coverage):
    output.mkdir(parents=True, exist_ok=True)
    for name, data in (("findings.json", findings), ("coverage.json", coverage)):
        (output / name).write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def provisional_report(repo, findings, coverage, output):
    """Utilisé tant que reporter.py n'est pas écrit."""
    lines = [f"# Audit de {repo.name}", "", "Rapport provisoire : findings non vérifiés.", ""]
    for f in findings:
        lines += [f"## [{f['axis']}] [{f['severity']}] {f['title']}",
                  f"- Fichier : {f['file']}, ligne {f['line_start']}",
                  f"- Problème : {f['description']}",
                  f"- Correction : {f['recommendation']}", ""]
    lines += ["## Erreurs et limites", ""]
    lines += [f"- {m}" for m in coverage["errors"] + coverage["limitations"]]
    (output / "audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="AuditAI")
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--axis", choices=AXES)
    args = parser.parse_args()

    repo = args.repo.resolve()
    if not repo.is_dir():
        parser.error(f"dépôt introuvable : {args.repo}")
    output = ROOT / "reports" / repo.name

    inventory = explore(repo)
    findings = []
    coverage = {"analyzed": {}, "skipped": inventory["skipped"],
                "limitations": [], "errors": list(inventory["errors"])}

    for axis in ([args.axis] if args.axis else AXES):
        result = run_agent(axis, repo, inventory)
        findings += result["findings"]
        coverage["analyzed"][axis] = result["analyzed_files"]
        coverage["limitations"] += result["limitations"]
        coverage["errors"] += result["errors"]
        save(output, findings, coverage)  # sauvegarde après chaque axe

    validate = getattr(validator, "validate", None)
    if validate:
        findings = validate(repo, findings)
    else:
        coverage["limitations"].append("Validation des preuves non disponible")
    save(output, findings, coverage)

    write = getattr(reporter, "write_report", provisional_report)
    write(repo, findings, coverage, output)
    print(f"Terminé : {output} ({len(findings)} findings, {len(coverage['errors'])} erreurs)")


if __name__ == "__main__":
    main()