"""Tests de l'outil sécurité (tools/security_tools.py).

Les dépôts de test sont créés dans un dossier temporaire : les fichiers .env.* sont
ignorés par .gitignore et aucun faux secret n'est versionné. Toutes les valeurs sont fausses.
"""

from pathlib import Path

import pytest

from tools.security_tools import analyze_repo

FIXTURE_DIR = Path(__file__).parent / "fixtures" / "security"


def depot(tmp_path: Path, fichiers: dict) -> Path:
    for nom, contenu in fichiers.items():
        chemin = tmp_path / nom
        chemin.parent.mkdir(parents=True, exist_ok=True)
        chemin.write_text(contenu, encoding="utf-8")
    return tmp_path


def secrets(reponse: dict, fichier: str) -> list[dict]:
    return [f for f in reponse["findings"] if f["file"] == fichier and f["reference"]["id"] == "CWE-798"]


# --- (a) Fichiers modèles .env.example et valeurs fictives -------------------

def test_valeurs_fictives_francaises_ignorees(tmp_path):
    """Négatif : les valeurs d'exemple d'un .env.example ne sont pas des secrets."""
    repo = depot(tmp_path, {".env.example": "PORT=3000\nJWT_SECRET=a-remplacer-en-production\n"
                                            "SMTP_PASSWORD=votre-mot-de-passe\nAPI_TOKEN=changez-moi\n"
                                            "DB_PASSWORD=a_definir\n"})
    assert secrets(analyze_repo(repo), ".env.example") == []


def test_valeur_fictive_francaise_dans_le_code_ignoree(tmp_path):
    """Négatif : même filtre dans le code."""
    repo = depot(tmp_path, {"src/config.js": 'module.exports = { password: "votre_mot_de_passe" };\n'})
    assert secrets(analyze_repo(repo), "src/config.js") == []


def test_modele_avec_valeur_realiste_suspect_mineur(tmp_path):
    """Positif : une valeur réaliste dans un modèle reste signalée, mais suspectée et mineure."""
    repo = depot(tmp_path, {".env.example": "JWT_SECRET=k8Qz2vLp9Xw4Tn\n"})
    trouves = secrets(analyze_repo(repo), ".env.example")
    assert len(trouves) == 1
    assert (trouves[0]["severity"], trouves[0]["status"]) == ("minor", "suspected")
    assert "k8Qz2vLp9Xw4Tn" not in trouves[0]["evidence"]  # masqué


def test_modele_avec_jeton_au_format_reel_reste_critique(tmp_path):
    """Négatif de la rétrogradation : un format de jeton reconnu reste critique, même dans un modèle."""
    cle = "AKIA" + "IOSFODNN7EXAMPLE"  # clé d'exemple publiée par AWS
    repo = depot(tmp_path, {".env.example": f"AWS_ACCESS_KEY_ID={cle}\n"})
    trouves = secrets(analyze_repo(repo), ".env.example")
    assert len(trouves) == 1
    assert (trouves[0]["severity"], trouves[0]["status"]) == ("critical", "confirmed")


def test_secret_dans_le_code_reste_critique(tmp_path):
    """Négatif de la rétrogradation : hors fichier modèle, un secret réaliste reste critique."""
    repo = depot(tmp_path, {"src/config.js": 'const jwtSecret = "k8Qz2vLp9Xw4Tn";\n'})
    trouves = secrets(analyze_repo(repo), "src/config.js")
    assert len(trouves) == 1
    assert (trouves[0]["severity"], trouves[0]["status"]) == ("critical", "confirmed")


# --- (c) Fixture tests/fixtures/security : XSS, hachage, cookies ---------------

@pytest.fixture(scope="module")
def fixture_securite() -> dict:
    return analyze_repo(FIXTURE_DIR)


def ligne(fichier: str, extrait: str) -> int:
    """Numéro de l'unique ligne du fichier de fixture qui contient l'extrait."""
    lignes = [n for n, l in enumerate((FIXTURE_DIR / fichier).read_text(encoding="utf-8").splitlines(), 1)
              if extrait in l]
    assert len(lignes) == 1, f"extrait ambigu ou absent : {extrait}"
    return lignes[0]


def constats(reponse: dict, fichier: str, cwe: str, numero: int | None = None) -> list[dict]:
    return [f for f in reponse["findings"] if f["file"] == fichier and f["reference"]["id"] == cwe
            and (numero is None or f["line_start"] == numero)]


def test_fixture_sans_erreur(fixture_securite):
    assert fixture_securite["errors"] == []


# CWE-79
def test_xss_parametre_url_confirme(fixture_securite):
    trouves = constats(fixture_securite, "public/xss.js", "CWE-79", ligne("public/xss.js", 'params.get("q")'))
    assert [(f["severity"], f["status"]) for f in trouves] == [("major", "confirmed")]


def test_xss_template_multiligne_suspect(fixture_securite):
    numero = ligne("public/xss.js", "liste.innerHTML = resultats.map")
    trouves = constats(fixture_securite, "public/xss.js", "CWE-79", numero)
    assert len(trouves) == 1 and trouves[0]["status"] == "suspected"
    assert "r.nom" in trouves[0]["description"] and trouves[0]["line_end"] > numero


@pytest.mark.parametrize("extrait", ['zone.innerHTML = "";', "<p>Chargement…</p>", "escapeHtml(r.nom)",
                                     "zone.textContent", 'zone.innerHTML == ""'])
def test_xss_negatifs(fixture_securite, extrait):
    assert constats(fixture_securite, "public/xss.js", "CWE-79", ligne("public/xss.js", extrait)) == []


# CWE-916
def test_hachage_md5_mot_de_passe_critique(fixture_securite):
    trouves = constats(fixture_securite, "src/motdepasse.js", "CWE-916", ligne("src/motdepasse.js", '"md5"'))
    assert [(f["severity"], f["status"]) for f in trouves] == [("critical", "confirmed")]


def test_bcrypt_cout_faible(fixture_securite):
    numero = ligne("src/motdepasse.js", "bcrypt.hash(password, 4)")
    assert len(constats(fixture_securite, "src/motdepasse.js", "CWE-916", numero)) == 1


@pytest.mark.parametrize("extrait", ["bcrypt.hash(password, 12)", '"sha256"'])
def test_hachage_negatifs(fixture_securite, extrait):
    numero = ligne("src/motdepasse.js", extrait)
    assert constats(fixture_securite, "src/motdepasse.js", "CWE-916", numero) == []


# CWE-1004 et CWE-614
def test_cookie_jeton_sans_httponly(fixture_securite):
    numero = ligne("src/cookies.js", 'res.cookie("token", jeton)')
    trouves = constats(fixture_securite, "src/cookies.js", "CWE-1004", numero)
    assert [(f["severity"], f["status"]) for f in trouves] == [("major", "confirmed")]


def test_cookie_httponly_desactive(fixture_securite):
    numero = ligne("src/cookies.js", "httpOnly: false")
    assert len(constats(fixture_securite, "src/cookies.js", "CWE-1004", numero)) == 1


def test_session_sans_secure_suspecte(fixture_securite):
    numero = ligne("src/cookies.js", "app.use(session({")
    trouves = constats(fixture_securite, "src/cookies.js", "CWE-614", numero)
    assert [(f["severity"], f["status"]) for f in trouves] == [("major", "suspected")]


@pytest.mark.parametrize("extrait", ['res.cookie("theme"', 'res.cookie("sid"'])
def test_cookies_negatifs(fixture_securite, extrait):
    numero = ligne("src/cookies.js", extrait)
    assert [f for f in fixture_securite["findings"]
            if f["file"] == "src/cookies.js" and f["line_start"] == numero] == []


def test_session_correcte_sans_constat(fixture_securite):
    assert [f for f in fixture_securite["findings"] if f["file"] == "src/cookies_ok.js"] == []


def test_total_fixture_securite(fixture_securite):
    assert len(fixture_securite["findings"]) == 7
