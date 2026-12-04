"""Outils déterministes de l'axe Green IT (membre 3).

Mesures réelles du poids des fichiers, sans modèle ni estimation CO2.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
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
        rules = json.loads((ROOT / "knowledge" / "green-it.json").read_text(encoding="utf-8-sig"))
        return next({"id": r["id"], "url": r["url"]} for r in rules if r["id"] == RULE_ID)
    except (OSError, ValueError, KeyError, TypeError, StopIteration):
        return None
