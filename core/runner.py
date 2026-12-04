"""Lancement d'un agent OpenCode (membre 3)."""
from pathlib import Path

AXES = ("security", "accessibility", "green-it")


def run_agent(axis: str, repo: Path, inventory: dict) -> dict:
    """Retourne {"findings", "analyzed_files", "limitations", "errors"}.

    TODO : `opencode run --agent <axis>` via subprocess (liste d'arguments),
    timeout, code retour, extraction du JSON final.
    """
    return {"findings": [], "analyzed_files": [], "limitations": [],
            "errors": [f"agent {axis} : non implémenté"]}
