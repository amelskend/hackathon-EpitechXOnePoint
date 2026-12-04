"""Listing sûr des fichiers d'un dépôt cible, partagé par les outils sécurité et Green IT.

Lecture seule (constitution, article 5) : aucun programme du dépôt n'est lancé.
git est appelé avec une liste d'arguments et core.fsmonitor=false, et seulement
si le dossier est bien la racine d'un dépôt git ; sinon le dossier est parcouru.
node_modules et .git ne sont jamais parcourus.
"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

IGNORED_DIRS = {"node_modules", ".git"}
LOCKFILES = {"package-lock.json", "yarn.lock", "pnpm-lock.yaml", "npm-shrinkwrap.json",
             "poetry.lock", "Pipfile.lock", "composer.lock", "Gemfile.lock", "Cargo.lock"}
MAX_TEXT_SIZE = 1_000_000  # au-delà (1 Mo), un fichier texte n'est pas analysé ligne à ligne
MAX_EVIDENCE = 200


def list_files(repo: Path) -> dict:
    """Liste les fichiers du dépôt.

    Retourne {"files": [chemins relatifs, séparateur /, hors node_modules/.git],
              "versioned": True si la liste vient de git ls-files,
              "node_modules_versioned": nombre de fichiers versionnés sous node_modules/}.
    """
    repo = Path(repo).resolve()
    git = ["git", "-c", "core.fsmonitor=false", "-C", str(repo)]
    try:
        racine = subprocess.run(git + ["rev-parse", "--show-toplevel"],
                                capture_output=True, timeout=30, check=True)
        if Path(racine.stdout.decode("utf-8", "replace").strip()).resolve() == repo:
            sortie = subprocess.run(git + ["ls-files", "-z"], capture_output=True, timeout=60, check=True)
            tous = [c for c in sortie.stdout.decode("utf-8", "replace").split("\0") if c]
            garde = [c for c in tous if not IGNORED_DIRS & set(Path(c).parts)]
            nm = sum(1 for c in tous if "node_modules" in Path(c).parts)
            return {"files": sorted(garde), "versioned": True, "node_modules_versioned": nm}
    except (OSError, subprocess.SubprocessError):
        pass  # git absent ou dossier hors dépôt : parcours simple ci-dessous

    fichiers = []
    for dossier, sous_dossiers, noms in os.walk(repo):
        sous_dossiers[:] = [d for d in sous_dossiers if d not in IGNORED_DIRS]
        for nom in noms:
            fichiers.append((Path(dossier) / nom).relative_to(repo).as_posix())
    return {"files": sorted(fichiers), "versioned": False, "node_modules_versioned": 0}


def is_safe(repo: Path, relative: str) -> bool:
    """Vrai fichier, dans le dépôt, hors node_modules/.git, sans lien symbolique."""
    if IGNORED_DIRS & set(Path(relative).parts):
        return False
    chemin = Path(repo) / relative
    if chemin.is_symlink() or not chemin.is_file():
        return False
    return chemin.resolve().is_relative_to(Path(repo).resolve())


def read_lines(path: Path) -> list[str] | None:
    """Lit un fichier texte (UTF-8, octets invalides remplacés). None s'il semble binaire."""
    donnees = path.read_bytes()
    if b"\0" in donnees[:8192]:
        return None
    return donnees.decode("utf-8", errors="replace").splitlines()


def line_number(text: str, index: int) -> int:
    """Numéro de ligne (à partir de 1) d'une position dans un texte."""
    return text.count("\n", 0, index) + 1
