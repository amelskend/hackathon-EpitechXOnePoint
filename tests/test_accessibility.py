"""Tests de l'outil accessibilité (T08) sur la fixture synthétique tests/fixtures/accessibility.

Les numéros de ligne sont retrouvés dans la fixture par leur contenu : ajouter un cas
ne casse pas les autres tests.
"""

from pathlib import Path

import pytest

from tools.accessibility_tools import analyze_repo

FIXTURE_DIR = Path(__file__).parent / "fixtures" / "accessibility"
FIXTURE = FIXTURE_DIR / "page_test.ejs"


@pytest.fixture(scope="module")
def reponse() -> dict:
    return analyze_repo(FIXTURE_DIR)


def ligne(extrait: str) -> int:
    """Numéro (à partir de 1) de l'unique ligne de la fixture qui contient l'extrait."""
    lignes = [n for n, l in enumerate(FIXTURE.read_text(encoding="utf-8").splitlines(), 1) if extrait in l]
    assert len(lignes) == 1, f"extrait ambigu ou absent : {extrait}"
    return lignes[0]


def constats(reponse: dict, numero: int, mot: str) -> list[dict]:
    return [f for f in reponse["findings"] if f["line_start"] == numero and mot in f["description"]]


def test_aucune_erreur(reponse):
    assert reponse["errors"] == []


# --- 3.3.2 : champ marqué obligatoire sans required ni aria-required ----------

def test_obligatoire_sans_required_positif(reponse):
    trouves = constats(reponse, ligne('class="champ obligatoire"'), "marqué obligatoire")
    assert len(trouves) == 1
    f = trouves[0]
    assert (f["severity"], f["status"]) == ("minor", "suspected")
    assert "WCAG" in f["reference"]["id"] and "3.3.2" in f["reference"]["id"]


@pytest.mark.parametrize("extrait", ['id="email-requis" required', 'name="pays_required" aria-required="true"'])
def test_obligatoire_avec_required_negatif(reponse, extrait):
    assert constats(reponse, ligne(extrait), "marqué obligatoire") == []


# --- 4.1.2 : élément interactif dont le seul texte est un symbole --------------

@pytest.mark.parametrize("extrait", ['<button class="menu">☰</button>', '<a href="/suivant">›</a>',
                                     '<span onclick="fermer()"'])
def test_symbole_seul_positif(reponse, extrait):
    trouves = constats(reponse, ligne(extrait), "Nom accessible non explicite")
    assert len(trouves) == 1
    f = trouves[0]
    assert (f["severity"], f["status"]) == ("major", "confirmed")
    assert "4.1.2" in f["reference"]["id"]


@pytest.mark.parametrize("extrait", ['<button aria-label="Fermer">×</button>', '<a href="/page/2">› Page 2</a>',
                                     "<button><%= icone %></button>"])
def test_symbole_seul_negatif(reponse, extrait):
    assert constats(reponse, ligne(extrait), "Nom accessible non explicite") == []


# --- Non-régression : constats attendus avant ces règles -----------------------

def test_total_fixture(reponse):
    # 15 constats avant l'ajout des deux règles, + 1 (3.3.2 obligatoire) + 3 (4.1.2 symboles).
    assert len(reponse["findings"]) == 19
