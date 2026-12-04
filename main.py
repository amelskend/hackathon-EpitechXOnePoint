import argparse
import json
from pathlib import Path

from core import reporter, validator
from core.explorer import explore
from core.masking import mask_data
from core.runner import AXES, MODEL, run_agent
from tools.green_tools import measure

ROOT = Path(__file__).resolve().parent


def save(output, findings, coverage):
    output.mkdir(parents=True, exist_ok=True)
    for name, data in (("findings.json", findings), ("coverage.json", coverage)):
        text = json.dumps(mask_data(data), indent=2, ensure_ascii=False)
        (output / name).write_text(text, encoding="utf-8")


def messages(coverage):
    """Toutes les erreurs et limites, globales puis par axe."""
    blocks = [coverage, *coverage["axes"].values()]
    return ([m for b in blocks for m in b["errors"]],
            [m for b in blocks for m in b["limitations"]])


def render(title, findings, coverage):
    lines = [f"# {title}", "", "Rapport provisoire : findings non vérifiés.", ""]
    for f in findings:
        lines += [f"## [{f['axis']}] [{f['severity']}] {f['title']}",
                  f"- Fichier : {f['file']}, ligne {f['line_start']}",
                  f"- Problème : {f['description']}",
                  f"- Correction : {f['recommendation']}", ""]
    lines += ["## Erreurs et limites", ""]
    errors, limitations = messages(coverage)
    lines += [f"- {m}" for m in errors + limitations]
    return "\n".join(lines) + "\n"


def version_paths(repo_name, axis, version):
    name = f"{axis}-v{version}"
    return (ROOT / "reports" / repo_name / f"{name}.json",
            ROOT / "traces" / "training" / repo_name / f"{name}.md")


def save_version(paths, title, findings, coverage):
    findings, coverage = mask_data(findings), mask_data(coverage)
    contents = (json.dumps(findings, indent=2, ensure_ascii=False), render(title, findings, coverage))
    for path, text in zip(paths, contents):
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8") as stream:  # "x" : n'écrase jamais
            stream.write(text)


def main():
    parser = argparse.ArgumentParser(description="AuditAI")
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--axis", choices=AXES)
    parser.add_argument("--version", type=int, help="entraînement : écrit <axe>-vN (demande --axis)")
    args = parser.parse_args()
    if args.version is not None and (args.version < 1 or not args.axis):
        parser.error("--version demande un numéro >= 1 et --axis")

    repo = args.repo.resolve()
    if not repo.is_dir():
        parser.error(f"dépôt introuvable : {args.repo}")
    output = ROOT / "reports" / repo.name
    paths = version_paths(repo.name, args.axis, args.version) if args.version else ()
    existing = [str(p) for p in paths if p.exists()]
    if existing:  # vérifié avant l'audit pour ne pas perdre de temps
        parser.error("version déjà existante : " + ", ".join(existing))

    inventory = explore(repo)
    findings = []
    coverage = {"model": MODEL, "tools": ["python"], "axes": {},
                "excluded": [{"file": s["path"], "reason": s["reason"]} for s in inventory["skipped"]],
                "limitations": ["OpenCode non utilisé (trop lent) : appel direct à Ollama en local"],
                "errors": list(inventory["errors"])}

    for axis in ([args.axis] if args.axis else AXES):
        result = run_agent(axis, repo, inventory)
        if axis == "green-it":
            result["findings"] = measure(repo, inventory) + result["findings"]  # mesures réelles
        if axis == "security":
            for finding in result["findings"]:
                finding["evidence"] = "(masquée)"
        findings += result["findings"]
        coverage["axes"][axis] = {key: result[key] for key in ("analyzed_files", "limitations", "errors")}
        if not args.version:
            save(output, findings, coverage)  # sauvegarde après chaque axe

    try:
        findings = validator.validate(repo, findings)
    except (AttributeError, NotImplementedError):
        coverage["limitations"].append("Validation des preuves non disponible : findings non vérifiés")

    if args.version:
        title = f"Audit de {repo.name} : {args.axis} v{args.version}"
        save_version(paths, title, findings, coverage)
        print(f"Terminé : {paths[0]} et {paths[1]} "
              f"({len(findings)} findings, {len(messages(coverage)[0])} erreurs)")
        return
    save(output, findings, coverage)

    reporter.write_report(repo, findings, coverage, output)
    print(f"Terminé : {output} ({len(findings)} findings, {len(messages(coverage)[0])} erreurs)")


if __name__ == "__main__":
    main()