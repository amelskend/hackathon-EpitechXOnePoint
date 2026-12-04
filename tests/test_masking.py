"""Tests du masquage des secrets et des traces du modèle (constitution, article 7).

Tous les secrets ci-dessous sont faux, écrits pour le test.
"""

import json
from pathlib import Path

import pytest

from core.masking import mask_data, mask_secret
from core.trace import log_llm_call, trace_path

FAUX_SECRET = "sk-test123456789"


def test_api_key_masquee():
    masque = mask_secret(f'api_key="{FAUX_SECRET}"')
    assert masque == 'api_key="sk-t****"'
    assert "123456789" not in masque


@pytest.mark.parametrize("texte, absent", [
    ('password = "Sup3rS3cretPass"', "Sup3rS3cretPass"),
    ("SECRET_KEY=abcdef0123456789", "abcdef0123456789"),
    ('{"token": "tok_9f8e7d6c5b4a"}', "tok_9f8e7d6c5b4a"),
    ("Authorization: Bearer eyJhbGciOi.payload123.signature99", "payload123"),
    ("postgres://admin:hunter2hunter2@db:5432/app", "hunter2hunter2"),
    ("const k = 'ghp_" + "a" * 36 + "'", "a" * 36),
    ("AKIAABCDEFGHIJKLMNOP", "ABCDEFGHIJKLMNOP"),
    ("-----BEGIN RSA PRIVATE KEY-----\nMIIEowIBAAKCAQEA\n-----END RSA PRIVATE KEY-----", "AKCAQEA"),
])
def test_formats_de_secrets(texte, absent):
    assert absent not in mask_secret(texte)


def test_valeur_courte_entierement_masquee():
    assert mask_secret("password=abc") == "password=****"


def test_idempotent_et_texte_normal_inchange():
    texte = f'api_key="{FAUX_SECRET}"'
    assert mask_secret(mask_secret(texte)) == mask_secret(texte)
    html = '<img src="logo.png"><input type="password" id="pwd-field">'
    assert mask_secret(html) == html


def test_mask_data_recursif():
    donnees = {"messages": [{"content": f"token={FAUX_SECRET}"}], "n": 3}
    assert mask_data(donnees) == {"messages": [{"content": "token=sk-t****"}], "n": 3}


def test_trace_masquee(tmp_path: Path):
    chemin = log_llm_call("depot-test", "accessibility", "qwen3.5:4b", {"temperature": 0},
                          prompt=f'api_key="{FAUX_SECRET}"', response=f'{{"fix": "token={FAUX_SECRET}"}}',
                          verdict="confirme", duration=1.2, traces_root=tmp_path)
    assert chemin == tmp_path / "depot-test" / "accessibility-llm.jsonl"
    contenu = chemin.read_text(encoding="utf-8")
    assert FAUX_SECRET not in contenu
    ligne = json.loads(contenu)
    assert ligne["prompt"] == 'api_key="sk-t****"' and ligne["verdict"] == "confirme"


@pytest.mark.parametrize("depot", ["../evil", "a/b", "..", ""])
def test_trace_refuse_les_noms_dangereux(depot):
    with pytest.raises(ValueError):
        trace_path(depot, "accessibility")


def test_trace_jamais_dans_targets():
    racine = Path(__file__).resolve().parent.parent / "targets" / "x"
    with pytest.raises(ValueError):
        trace_path("depot", "accessibility", traces_root=racine)
