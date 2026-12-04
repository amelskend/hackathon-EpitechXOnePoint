"""Tests du reporter (T17, T18) : trois fichiers, sections obligatoires, secrets masqués, erreurs visibles.

Tous les secrets ci-dessous sont faux, écrits pour le test.
"""

import json
from pathlib import Path

import pytest

from core.reporter import check_output, md_text, write_report

FAUX_SECRET = "sk-test123456789"


def finding(**champs) -> dict:
    """Finding valide minimal, modifiable champ par champ."""
    base = {
        "axis": "security", "title": "Secret en dur", "severity": "critical", "status": "confirmed",
        "confidence": "high", "file": "src/config.js", "line_start": 3, "line_end": 3,
        "evidence": f'const api_key = "{FAUX_SECRET}";', "description": "Clé d'API écrite dans le code.",
        "impact": "Utilisation frauduleuse de l'API.",
        "reference": {"id": "CWE-798", "url": "https://cwe.mitre.org/data/definitions/798.html"},
        "recommendation": "Lire la clé depuis une variable d'environnement.",
        "suggested_fix": f'const api_key = process.env.API_KEY; // ancien : token={FAUX_SECRET}',
        "detected_by": ["python"], "id": "SEC-001",
    }
    return {**base, **champs}


@pytest.fixture
def rapport(tmp_path: Path):
    """Lance write_report sur un cas mixte et renvoie (dossier, findings.json, coverage.json, audit.md)."""
    repo = tmp_path / "depot-test"
    repo.mkdir()
    findings = [
        finding(axis="accessibility", title="Image sans alt", severity="minor", status="suspected",
                confidence="medium", file="index.html", evidence='<img src="a.png">', id="A11Y-001",
                reference=None, suggested_fix=None),
        finding(),
    ]
    coverage = {
        "model": "qwen3.5:4b",
        "axes": {
            "security": {"analyzed_files": ["src/config.js"], "limitations": [], "errors": []},
            "accessibility": {"analyzed_files": ["index.html"],
                              "limitations": ["Analyse statique : rendu non vérifié."],
                              "errors": [f"trace non écrite : password={FAUX_SECRET}"]},
            # green-it absent : axe non lancé
        },
        "excluded": [{"file": "dist/app.js", "reason": "code généré"}],
        "rejected": [{"title": "x", "reason": "ligne inexistante"}, {"title": "y", "reason": "ligne inexistante"}],
    }
    sortie = tmp_path / "reports" / "depot-test"
    write_report(repo, findings, coverage, sortie, reports_root=tmp_path / "reports")
    return (sortie,
            json.loads((sortie / "findings.json").read_text(encoding="utf-8")),
            json.loads((sortie / "coverage.json").read_text(encoding="utf-8")),
            (sortie / "audit.md").read_text(encoding="utf-8"))


def test_trois_fichiers_et_aucun_secret(rapport):
    sortie, *_ = rapport
    for nom in ("findings.json", "coverage.json", "audit.md"):
        contenu = (sortie / nom).read_text(encoding="utf-8")
        assert FAUX_SECRET not in contenu and "123456789" not in contenu, nom
    assert not list(sortie.glob("*.tmp"))


def test_sections_obligatoires(rapport):
    _, _, _, md = rapport
    for section in ("## Synthèse", "## Couverture par axe", "## Problèmes confirmés (1)",
                    "## Problèmes suspectés (1)", "## Non-applicabilité", "## Limites",
                    "## Erreurs", "## Contrôle des preuves", "## Fichiers non analysés"):
        assert section in md, section
    assert "**Commit audité** : inconnu" in md and "qwen3.5:4b" in md


def test_confirmes_avant_suspectes(rapport):
    _, donnees, _, md = rapport
    assert [f["status"] for f in donnees["findings"]] == ["confirmed", "suspected"]
    assert md.index("SEC-001") < md.index("A11Y-001")
    assert "[CWE-798](https://cwe.mitre.org/data/definitions/798.html)" in md
    assert "aucune référence vérifiée" in md


def test_axe_en_erreur_et_axe_non_lance_visibles(rapport):
    _, _, couverture, md = rapport
    assert couverture["axes"]["accessibility"]["status"] == "partial"
    assert couverture["axes"]["green-it"]["status"] == "not_run"
    assert "non lancé (erreur)" in md and "Une erreur n'est pas une absence de problème" in md
    assert "> **Attention**" in md


def test_rejets_et_exclusions(rapport):
    _, _, couverture, md = rapport
    assert couverture["rejected_by_reason"] == {"ligne inexistante": 2}
    assert "| ligne inexistante | 2 |" in md
    assert couverture["excluded"] == [{"file": "dist/app.js", "reason": "code généré"}]


def test_axe_non_applicable_et_aucune_erreur(tmp_path: Path):
    axes = {a: {"analyzed_files": ["a"], "limitations": [], "errors": []} for a in ("security", "green-it")}
    axes["accessibility"] = {"analyzed_files": [], "errors": [], "limitations": [
        "Axe accessibilité non applicable : aucun fichier HTML ou EJS dans le dépôt."]}
    sortie = tmp_path / "reports" / "api"
    write_report(tmp_path, [], {"axes": axes, "rejected": []}, sortie, reports_root=tmp_path / "reports")
    md = (sortie / "audit.md").read_text(encoding="utf-8")
    assert "- **Accessibilité** : Axe accessibilité non applicable" in md
    assert "Aucune erreur pendant l'audit." in md
    assert "Aucun finding rejeté par le validator." in md


@pytest.mark.parametrize("sortie", ["ailleurs", "reports", "reports/../hors"])
def test_ecriture_limitee_a_reports(tmp_path: Path, sortie):
    with pytest.raises(ValueError):
        check_output(tmp_path / sortie, reports_root=tmp_path / "reports")


def test_markdown_neutralise_le_contenu_non_fiable():
    texte = md_text('<script>alert(1)</script> [lien](http://x) a|b\nligne')
    assert "<script>" not in texte and "](" not in texte.replace("\\](", "")
    assert "\n" not in texte and "\\|" in texte
