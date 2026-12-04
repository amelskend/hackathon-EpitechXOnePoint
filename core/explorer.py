"""Inventaire du dépôt cible (membre 3)."""
from pathlib import Path


def explore(repo: Path) -> dict:
    """Retourne {"files": [...], "skipped": [...], "errors": [...]}.

    TODO : git ls-files -z, tailles, manifests, exclusions tracées,
    liens symboliques hors du dépôt ignorés.
    """
    return {"files": [], "skipped": [], "errors": ["explorer : non implémenté"]}
