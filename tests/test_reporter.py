"""Tests du reporter (T17, T18) : trois fichiers, sections obligatoires, secrets masqués, erreurs visibles.

Tous les secrets ci-dessous sont faux, écrits pour le test.
"""

import json
import re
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


# --- Rapport détaillé, axes d'amélioration et tableau de bord -----------------

def test_dashboard_ecrit_sans_secret_ni_ressource_externe(rapport):
    sortie, *_ = rapport
    page = (sortie / "dashboard.html").read_text(encoding="utf-8")
    assert page.startswith("<!DOCTYPE html>") and '<html lang="fr">' in page
    assert FAUX_SECRET not in page and "123456789" not in page
    assert not re.search(r'<(?:script|link|img)[^>]+(?:src|href)="https?://', page)  # tout est embarqué


def test_dashboard_echappe_le_contenu_du_depot(tmp_path: Path):
    repo = tmp_path / "depot"
    repo.mkdir()
    piege = finding(title="<script>alert(1)</script>", evidence='<img src=x onerror="alert(2)">')
    write_report(repo, [piege], {"axes": {}}, tmp_path / "reports" / "depot", reports_root=tmp_path / "reports")
    page = (tmp_path / "reports" / "depot" / "dashboard.html").read_text(encoding="utf-8")
    assert "<script>alert(1)</script>" not in page and "&lt;script&gt;alert(1)" in page
    assert 'onerror="alert(2)"' not in page


FICHE_SECTIONS = ("**Problème**", "**Pourquoi c'est important**", "**Qui est touché**", "**Où**",
                  "**Comment corriger**", "**Référence**", "**Effort**", "**Statut**")


def fiche_md(md: str, identifiant: str) -> str:
    """Texte de la fiche d'un constat dans audit.md (de son titre au titre suivant)."""
    debut = md.index(f"### {identifiant} ·")
    fin = md.find("\n## ", debut + 1)
    suivant = md.find("\n### ", debut + 1)
    return md[debut:min(x for x in (fin, suivant, len(md)) if x != -1)]


def test_fiche_complete_depuis_le_catalogue(rapport):
    """Constat dont la règle est au catalogue (CWE-798) : toutes les rubriques, étapes et avant/après."""
    _, _, _, md = rapport
    fiche = fiche_md(md, "SEC-001")
    for section in FICHE_SECTIONS:
        assert section in fiche, section
    assert "Avant :" in fiche and "Après :" in fiche and "1. " in fiche
    assert "**Effort** : faible" in fiche


def test_fiche_complete_avec_le_code_de_secours(rapport):
    """Constat sans fiche au catalogue : toutes les rubriques quand même, effort « non estimé »."""
    _, _, _, md = rapport
    fiche = fiche_md(md, "A11Y-001")
    for section in FICHE_SECTIONS:
        assert section in fiche, section
    assert "**Effort** : non estimé" in fiche and "lecteur d'écran" in fiche


def test_resume_executif_plan_et_couverture_en_fin(rapport):
    _, _, couverture, md = rapport
    resume = md[md.index("## Résumé exécutif"):md.index("## Synthèse")]
    assert 3 <= len(re.findall(r"^\d\. ", resume, re.MULTILINE)) <= 5
    assert "État global" in resume and "Première action" in resume
    assert "| Tout de suite (1) | Cette semaine (0) | Plus tard (1) |" in md
    assert [g["horizon"] for g in couverture["improvement_plan"]] == ["now", "later"]
    assert md.index("## Problèmes suspectés") < md.index("## Couverture par axe") < md.index("## Limites")


def test_dashboard_structure(rapport):
    sortie, *_ = rapport
    page = (sortie / "dashboard.html").read_text(encoding="utf-8")
    for morceau in ("Chiffres clés", "Total des constats", "Constats par axe et par sévérité", "Top 5 des priorités",
                    "Tout de suite (1)", "Cette semaine (0)", "Plus tard (1)", 'id="filtre-axe"', 'id="filtre-sev"',
                    "Pourquoi c'est important", "Qui est touché", "Comment corriger"):
        assert morceau in page, morceau
    assert page.count('<details class="f"') == 2
    assert "<script src=" not in page and "@import" not in page and "url(http" not in page


def test_niveau_de_risque_ignore_les_suspectes():
    from core.reporter import risk_level
    assert risk_level([finding(severity="critical", status="suspected")])["level"] == "none"
    assert risk_level([finding(severity="major", status="confirmed")])["label"] == "Modéré"
