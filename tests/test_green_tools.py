"""Tests des mesures de poids Green IT (cas positif et cas négatifs)."""
from pathlib import Path

from tools.green_tools import measure


def inventaire(*entrees, ecartes=()):
    return {"files": list(entrees), "skipped": list(ecartes)}


def fichier(path, size, ext=".png"):
    return {"path": path, "ext": ext, "size": size}


def test_image_trop_lourde_signalee():
    resultats = measure(Path("."), inventaire(ecartes=[fichier("a.png", 300_000)]))

    assert len(resultats) == 1
    constat = resultats[0]
    assert constat["axis"] == "green-it"
    assert constat["severity"] == "minor"
    assert constat["evidence"] == "size_bytes: 300000"
    assert constat["detected_by"] == ["python"]
    assert constat["reference"]["id"] == "RGESN-2024-poids-ressources"


def test_image_tres_lourde_majeure():
    resultats = measure(Path("."), inventaire(fichier("a.png", 1_000_001)))

    assert [c["severity"] for c in resultats] == ["major"]


def test_fichier_au_seuil_non_signale():
    assert measure(Path("."), inventaire(fichier("a.png", 200_000))) == []


def test_dossier_et_taille_inconnue_ignores():
    inventaire_ecarte = inventaire(ecartes=[
        fichier("node_modules/", 5_000_000, ext=""),
        fichier("b.png", None),
    ])

    assert measure(Path("."), inventaire_ecarte) == []
