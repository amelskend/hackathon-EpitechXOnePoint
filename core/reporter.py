"""Génération des rapports JSON et Markdown (membre 2)."""
import json
from pathlib import Path


def write_report(repo: Path, findings: list, coverage: dict, output: Path) -> None:
    """TODO : commit audité, modèle, sévérités, détail de chaque finding."""
    output.mkdir(parents=True, exist_ok=True)
    for name, data in (("findings.json", findings), ("coverage.json", coverage)):
        (output / name).write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

    lines = [f"# Audit de {repo.name}", ""]
    if coverage["errors"]:
        lines += ["**Audit incomplet : l'absence de finding ne signifie pas l'absence de problème.**", ""]
    lines += [f"Findings : {len(findings)}", ""]
    lines += [f"- [{f.get('severity')}] {f.get('title')} ({f.get('file')}:{f.get('line_start')})"
              for f in findings]
    lines += ["", "## Erreurs et limites", ""]
    lines += [f"- {m}" for m in coverage["errors"] + coverage["limitations"]]
    (output / "audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
