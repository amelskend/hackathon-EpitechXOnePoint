"""Inventaire du dépôt cible (membre 3). Lecture seule, rien n'est exécuté."""
import os
import subprocess
from pathlib import Path

MAX_SIZE = 200_000  # octets : au-delà, le fichier n'est pas donné aux agents
DEPENDENCY_DIRS = {"node_modules", "vendor", ".venv"}
GENERATED_DIRS = {"dist", "build", "coverage", ".next", "out"}
LOCK_FILES = {"package-lock.json", "yarn.lock", "pnpm-lock.yaml"}
BINARY_EXTS = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".avif", ".ico", ".bmp",
    ".woff", ".woff2", ".ttf", ".otf", ".eot", ".mp3", ".mp4", ".webm",
    ".pdf", ".zip", ".gz", ".db", ".sqlite", ".exe", ".dll",
}
# L'ordre des clés donne la priorité d'analyse.
CATEGORIES = {
    "source": {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".py"},
    "template": {".html", ".htm", ".ejs"},
    "style": {".css", ".scss"},
    "config": {".json", ".yml", ".yaml", ".conf", ".toml"},
}


def explore(repo: Path) -> dict:
    """Retourne {"files": [...], "skipped": [...], "errors": [...]}.

    Chaque entrée a "path" (relatif, avec des /), "ext" et "size" ;
    les entrées de "skipped" ont en plus "reason".
    """
    repo = repo.resolve()
    result = {"files": [], "skipped": [], "errors": []}

    for rel in sorted(_list_files(repo, result)):
        path = repo / rel
        entry = {"path": rel, "ext": path.suffix.lower(), "size": None}
        try:
            if not path.resolve().is_relative_to(repo):
                result["skipped"].append({**entry, "reason": "lien hors du dépôt"})
                continue
            if not path.is_file():
                result["skipped"].append({**entry, "reason": "absent ou non régulier"})
                continue
            entry["size"] = path.stat().st_size
        except OSError as exc:
            result["errors"].append(f"explorer : {rel} illisible ({exc.strerror})")
            continue
        reason = _skip_reason(rel, entry)
        if reason:
            result["skipped"].append({**entry, "reason": reason})
        else:
            result["files"].append({**entry, "category": _category(entry)})

    order = [*CATEGORIES, "autre"]
    result["files"].sort(key=lambda f: (order.index(f["category"]), f["path"]))

    if not result["files"]:
        result["errors"].append("explorer : aucun fichier à analyser")
    return result


def _category(entry: dict) -> str:
    if entry["path"].split("/")[-1] == "Dockerfile":
        return "config"
    return next((name for name, exts in CATEGORIES.items() if entry["ext"] in exts), "autre")


def _list_files(repo: Path, result: dict) -> list:
    """Fichiers versionnés si la cible est un dépôt Git, sinon parcours du dossier."""
    # Sans .git propre, git remonterait au dépôt parent (qui ignore targets/).
    if (repo / ".git").exists():
        try:
            out = subprocess.run(["git", "-C", str(repo), "ls-files", "-z"],
                                 capture_output=True, check=True, timeout=60).stdout
            return [p for p in out.decode("utf-8", errors="surrogateescape").split("\0") if p]
        except (OSError, subprocess.SubprocessError) as exc:
            result["errors"].append(f"explorer : git ls-files a échoué, parcours du dossier ({exc})")

    files = []
    for root, dirs, names in os.walk(repo):  # ne suit pas les liens vers des dossiers
        base = Path(root)
        for name in list(dirs):
            rel = (base / name).relative_to(repo).as_posix()
            if name == ".git":
                dirs.remove(name)
            elif name in DEPENDENCY_DIRS:
                dirs.remove(name)
                result["skipped"].append({"path": rel + "/", "ext": "", "size": _dir_size(base / name),
                                          "reason": "dépendances"})
        files += [(base / name).relative_to(repo).as_posix() for name in names]
    return files


def _dir_size(path: Path) -> int:
    total = 0
    for root, _, names in os.walk(path):
        for name in names:
            try:
                total += os.lstat(os.path.join(root, name)).st_size
            except OSError:
                pass
    return total


def _skip_reason(rel: str, entry: dict):
    parts = rel.split("/")
    name = parts[-1].lower()
    if DEPENDENCY_DIRS & set(parts[:-1]):
        return "dépendances"
    if (name == ".env" or name.startswith(".env.")) and name != ".env.example":
        return "secret potentiel, contenu non lu"
    if GENERATED_DIRS & set(parts[:-1]) or ".min." in name or name.endswith(".map"):
        return "généré ou minifié"
    if name in LOCK_FILES:
        return "lockfile, réservé aux outils"
    if entry["ext"] in BINARY_EXTS:
        return "binaire"
    if entry["size"] > MAX_SIZE:
        return "trop volumineux"
    return None
