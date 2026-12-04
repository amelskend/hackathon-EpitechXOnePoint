"""Outils déterministes de l'axe Green IT : version minimale en Python pur.

Mesures réelles uniquement (constitution, article 4), aucune estimation CO2 :
- images de plus de 500 Ko (taille mesurée, dimensions via Pillow si disponible)
- polices et scripts externes chargés dans le HTML (et @import / @font-face des CSS)
- dépendances lourdes connues dans package.json (moment, lodash complet, jquery)
- fichiers de plus de 1 Mo versionnés, et dossier node_modules versionné

Règles et références : knowledge/green-it.json. Lecture seule du dépôt (article 5).
Renvoie un agent_response conforme à schemas/finding.schema.json.

Utilisation : python tools/green_tools.py targets/<depot>
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from core.masking import mask_secret  # noqa: E402
from tools.repo_files import (LOCKFILES, MAX_EVIDENCE, MAX_TEXT_SIZE,  # noqa: E402
                              is_safe, line_number, list_files, read_lines)

CATALOGUE_PATH = PROJECT_ROOT / "knowledge" / "green-it.json"

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tif", ".tiff", ".webp", ".avif", ".svg", ".ico"}
PAGE_EXTENSIONS = {".html", ".htm", ".ejs"}
STYLE_EXTENSIONS = {".css", ".scss"}
IMAGE_LIMIT = 500 * 1024
BIG_FILE_LIMIT = 1024 * 1024

HEAVY_DEPENDENCIES = {
    "moment": "moment (bibliothèque de dates volumineuse, non modulaire)",
    "moment-timezone": "moment-timezone (embarque les données de fuseaux horaires)",
    "lodash": "lodash complet (importé en bloc au lieu de fonctions unitaires)",
    "jquery": "jquery (remplaçable par les API DOM natives)",
}

EXTERNAL = r"""((?:https?:)?//[^"'\s>)]+)"""
SCRIPT_SRC = re.compile(rf"""<script\b[^>]*?\bsrc\s*=\s*["']?{EXTERNAL}""", re.IGNORECASE | re.DOTALL)
LINK_HREF = re.compile(rf"""<link\b[^>]*?\bhref\s*=\s*["']?{EXTERNAL}""", re.IGNORECASE | re.DOTALL)
CSS_IMPORT = re.compile(rf"""@import\s+(?:url\(\s*)?["']?{EXTERNAL}""", re.IGNORECASE)
FONT_URL = re.compile(rf"""url\(\s*["']?{EXTERNAL}""", re.IGNORECASE)
FONT_HINT = re.compile(r"fonts\.googleapis|fonts\.gstatic|typekit|fonts\.bunny|fontawesome|font-awesome|"
                       r"\.(?:woff2?|ttf|otf|eot)(?:[?#]|$)", re.IGNORECASE)

LIMITATIONS = [
    "Mesures statiques sur les fichiers du dépôt : le poids réellement transféré (compression, cache, "
    "chargement différé) n'est pas mesuré, aucune estimation CO2 n'est produite.",
    "Les ressources externes ajoutées dynamiquement en JavaScript ne sont pas détectées.",
]


def load_rules(path: Path = CATALOGUE_PATH) -> dict:
    """Règles indexées par identifiant ; la référence vient du catalogue (article 4)."""
    with open(path, encoding="utf-8") as fichier:
        return {r["id"]: r for r in json.load(fichier)["rules"]}


def human_size(octets: int) -> str:
    if octets >= 1024 * 1024:
        return f"{octets / (1024 * 1024):.1f} Mo ({octets} octets)"
    return f"{octets / 1024:.0f} Ko ({octets} octets)"


def make_finding(ctx: dict, rule_id: str, line: int | None, evidence: str, description: str,
                 impact: str, severity: str | None = None, status: str = "confirmed",
                 confidence: str = "high") -> dict:
    """Finding conforme au schéma ; titre, correction et référence recopiés du catalogue."""
    regle = ctx["rules"][rule_id]
    return {
        "axis": "green-it",
        "title": regle["title"],
        "severity": severity or regle.get("severity", "minor"),
        "status": status,
        "confidence": confidence,
        "file": ctx["path"],
        "line_start": line,
        "line_end": line,
        "evidence": (mask_secret(evidence) or "")[:MAX_EVIDENCE * 2],
        "description": description,
        "impact": impact,
        "reference": {"id": regle["reference_id"], "url": regle["url"]} if regle.get("url") else None,
        "recommendation": regle["correction"],
        "suggested_fix": None,
        "detected_by": ["python"],
    }


def image_dimensions(path: Path) -> str:
    """Dimensions lues dans l'en-tête de l'image (Pillow), ou chaîne vide si indisponible."""
    try:
        from PIL import Image
        with Image.open(path) as image:
            return f", {image.width} x {image.height} px"
    except Exception:
        return ""


def check_image(ctx: dict, chemin: Path, taille: int) -> list[dict]:
    if taille <= IMAGE_LIMIT:
        return []
    return [make_finding(
        ctx, "GREEN-IMG-WEIGHT", None, f"Taille mesurée : {human_size(taille)}{image_dimensions(chemin)}",
        f"Image de {human_size(taille)}, au-delà du seuil de 500 Ko.",
        "Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée "
        "augmentent, surtout sur les réseaux lents.",
        severity="major" if taille > 2 * BIG_FILE_LIMIT else "minor")]


def check_external_resources(ctx: dict, lines: list[str], page: bool) -> list[dict]:
    """Polices et scripts chargés depuis un domaine externe."""
    texte = "\n".join(lines)
    resultats, vus = [], set()

    def ajouter(rule_id: str, index: int, url: str, quoi: str, impact: str) -> None:
        numero = line_number(texte, index)
        if (rule_id, numero, url) in vus:
            return
        vus.add((rule_id, numero, url))
        resultats.append(make_finding(ctx, rule_id, numero, lines[numero - 1].strip()[:MAX_EVIDENCE],
                                      f"{quoi} depuis un domaine externe : {url}", impact))

    impact_police = ("Requêtes supplémentaires vers un tiers à chaque visite, poids des fichiers de police "
                     "et affichage retardé du texte.")
    impact_script = ("Requête et exécution d'un script tiers à chaque visite : poids transféré, temps CPU "
                     "et dépendance à un domaine externe.")
    if page:
        for m in SCRIPT_SRC.finditer(texte):
            ajouter("GREEN-EXT-SCRIPT", m.start(), m.group(1), "Script chargé", impact_script)
        for m in LINK_HREF.finditer(texte):
            if FONT_HINT.search(m.group(1)):
                ajouter("GREEN-EXT-FONT", m.start(), m.group(1), "Police chargée", impact_police)
    for motif in (CSS_IMPORT, FONT_URL):
        for m in motif.finditer(texte):
            if FONT_HINT.search(m.group(1)):
                ajouter("GREEN-EXT-FONT", m.start(), m.group(1), "Police chargée", impact_police)
    return resultats


def check_package_json(ctx: dict, lines: list[str]) -> list[dict]:
    """Dépendances lourdes connues déclarées dans dependencies (livrées aux utilisateurs)."""
    try:
        donnees = json.loads("\n".join(lines))
    except ValueError:
        return []
    dependances = (donnees.get("dependencies") or {}) if isinstance(donnees, dict) else {}
    if not isinstance(dependances, dict):
        return []
    resultats = []
    for nom, explication in HEAVY_DEPENDENCIES.items():
        if nom not in dependances:
            continue
        motif = re.compile(rf'"{re.escape(nom)}"\s*:\s*"[^"]*"')
        numero, evidence = None, f'"{nom}": "{dependances[nom]}"'
        for i, ligne in enumerate(lines, start=1):
            if (m := motif.search(ligne)):
                numero = i
                evidence = ligne.strip() if len(ligne.strip()) <= MAX_EVIDENCE else m.group(0)
                break
        resultats.append(make_finding(
            ctx, "GREEN-HEAVY-DEP", numero, evidence,
            f"Dépendance {explication}, déclarée en version {dependances[nom]}.",
            "Le code de la dépendance alourdit le bundle livré à chaque utilisateur alors que des "
            "alternatives natives ou plus légères existent."))
    return resultats


def analyze_repo(repo: Path) -> dict:
    """Analyse Green IT d'un dépôt ; renvoie un agent_response."""
    response = {"findings": [], "analyzed_files": [], "limitations": list(LIMITATIONS), "errors": []}
    repo = Path(repo).resolve()
    if not repo.is_dir():
        response["errors"].append(f"Dépôt introuvable : {repo.name}")
        return response
    try:
        rules = load_rules()
    except (OSError, ValueError, KeyError) as exc:
        response["errors"].append(f"Catalogue knowledge/green-it.json illisible ({exc.__class__.__name__}).")
        return response

    listing = list_files(repo)
    if not listing["versioned"]:
        response["limitations"].append("Dossier hors dépôt git : la règle « fichier versionné » porte sur "
                                        "les fichiers présents dans le dossier.")
    if listing["node_modules_versioned"]:
        ctx = {"path": "node_modules", "rules": rules}
        response["findings"].append(make_finding(
            ctx, "GREEN-BIG-FILE", None,
            f"{listing['node_modules_versioned']} fichier(s) versionné(s) sous node_modules/ (git ls-files)",
            "Le dossier node_modules (dépendances installées) est versionné dans le dépôt.",
            "Chaque clone télécharge et stocke des milliers de fichiers regénérables, ce qui multiplie "
            "le stockage et le transfert.", severity="major"))

    for relative in listing["files"]:
        if not is_safe(repo, relative):
            continue
        chemin = repo / relative
        ctx = {"path": relative, "rules": rules}
        extension = chemin.suffix.lower()
        try:
            taille = chemin.stat().st_size
            response["analyzed_files"].append(relative)
            if extension in IMAGE_EXTENSIONS:
                response["findings"] += check_image(ctx, chemin, taille)
            elif taille > BIG_FILE_LIMIT and chemin.name not in LOCKFILES:
                response["findings"].append(make_finding(
                    ctx, "GREEN-BIG-FILE", None, f"Taille mesurée : {human_size(taille)}",
                    f"Fichier versionné de {human_size(taille)}, au-delà du seuil de 1 Mo.",
                    "Le fichier alourdit chaque clone et, s'il est servi au navigateur, chaque chargement.",
                    severity="major" if taille > 10 * BIG_FILE_LIMIT else "minor"))

            if taille > MAX_TEXT_SIZE:
                continue
            if extension in PAGE_EXTENSIONS | STYLE_EXTENSIONS:
                lines = read_lines(chemin)
                if lines is not None:
                    response["findings"] += check_external_resources(ctx, lines, extension in PAGE_EXTENSIONS)
            elif chemin.name == "package.json":
                lines = read_lines(chemin)
                if lines is not None:
                    response["findings"] += check_package_json(ctx, lines)
        except Exception as exc:  # un fichier qui plante ne bloque pas les autres
            response["errors"].append(f"{relative} : analyse interrompue ({exc.__class__.__name__}: {exc}).")

    response["findings"].sort(key=lambda f: (f["file"], f["line_start"] or 0))
    return response


# --- Mesures du membre Green IT (branche dev) : utilisées par le mode agent (main.py --version) ---
# Poids réels des fichiers listés par core.explorer ; aucune estimation CO2.

ROOT = PROJECT_ROOT
RULE_ID = "RGESN-2024-poids-ressources"
# type -> (extensions, seuil en octets au-delà duquel on signale)
LIMITS = {
    "Image": ({".png", ".jpg", ".jpeg", ".gif", ".webp", ".avif", ".bmp", ".svg"}, 200_000),
    "Police": ({".woff", ".woff2", ".ttf", ".otf", ".eot"}, 100_000),
    "Média": ({".mp3", ".mp4", ".webm"}, 1_000_000),
    "Script ou feuille de style": ({".js", ".css", ".map"}, 200_000),
}
ADVICE = {
    "Image": "Redimensionner, compresser et utiliser WebP ou AVIF.",
    "Police": "Limiter les graisses, créer un sous-ensemble et préférer WOFF2.",
    "Média": "Compresser et ne charger le média qu'à la demande.",
    "Script ou feuille de style": "Retirer le code inutile, minifier et découper le chargement.",
}


def measure(repo: Path, inventory: dict) -> list:
    """Findings pour les fichiers trop lourds listés par l'explorer."""
    reference = _reference()
    findings = []
    for entry in inventory["files"] + inventory["skipped"]:
        path, size = entry["path"], entry.get("size")
        if size is None or path.endswith("/"):  # dossiers de dépendances
            continue
        for kind, (extensions, limit) in LIMITS.items():
            if entry["ext"] in extensions and size > limit:
                findings.append({
                    "axis": "green-it",
                    "title": f"{kind} trop lourd(e) : {size // 1000} Ko",
                    "severity": "major" if size > 5 * limit else "minor",
                    "status": "suspected",
                    "confidence": "high",
                    "file": path,
                    "line_start": None,
                    "line_end": None,
                    "evidence": f"size_bytes: {size}",
                    "description": f"Taille mesurée : {size} octets, seuil retenu : {limit} octets. "
                                   "L'usage réel du fichier reste à vérifier.",
                    "impact": "Données transférées et temps de chargement plus élevés.",
                    "reference": reference,
                    "recommendation": ADVICE[kind],
                    "suggested_fix": None,
                    "detected_by": ["python"],
                })
    return findings


def _reference():
    try:
        data = json.loads((ROOT / "knowledge" / "green-it.json").read_text(encoding="utf-8-sig"))
        rules = data.get("rules", []) if isinstance(data, dict) else data  # les deux formats du catalogue
        return next({"id": r["id"], "url": r["url"]} for r in rules if r["id"] == RULE_ID)
    except (OSError, ValueError, KeyError, TypeError, StopIteration):
        return None


def main(argv: list[str] | None = None) -> int:
    """Affiche l'agent_response Green IT du dépôt passé en argument."""
    import argparse
    parser = argparse.ArgumentParser(description="Analyse Green IT d'un dépôt (mesures réelles).")
    parser.add_argument("repo", type=Path)
    args = parser.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(analyze_repo(args.repo), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
