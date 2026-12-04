"""Validation déterministe des findings (membre 1)."""
from pathlib import Path


def validate(repo: Path, findings: list) -> list:
    """TODO : schéma, chemin, lignes, preuve, références, doublons.

    Tant que rien n'est vérifié, aucun finding ne reste « confirmed ».
    """
    return [{**f, "status": "suspected"} for f in findings]
