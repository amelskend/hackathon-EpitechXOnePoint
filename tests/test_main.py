"""Tests de l'orchestrateur main.py : liste des fichiers non analysés (coverage["excluded"])."""

from pathlib import Path

from main import excluded_files


def depot(tmp_path: Path) -> Path:
    fichiers = {
        "index.html": "<html lang=\"fr\"></html>\n",
        "src/app.js": "console.log('ok');\n",
        "style.css": "body { color: #000; }\n",
        "img/logo.svg": "<svg></svg>\n",
        "README.md": "# Projet\n",
        ".gitignore": "node_modules/\n",
        "package-lock.json": "{}\n",
        "node_modules/lib/index.js": "module.exports = 1;\n",
    }
    for nom, contenu in fichiers.items():
        (tmp_path / nom).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / nom).write_text(contenu, encoding="utf-8")
    return tmp_path


REPONSES = {
    "security": {"analyzed_files": ["index.html", "src/app.js"]},
    "accessibility": {"analyzed_files": ["index.html", "style.css"]},
    "green-it": {"analyzed_files": ["index.html", "src/app.js", "style.css", "img/logo.svg", "README.md",
                                    ".gitignore", "package-lock.json"]},
}


def test_fichiers_lus_par_aucun_outil_de_contenu_sont_exclus(tmp_path):
    """Positif : image, documentation, lockfile et type non couvert apparaissent, avec leur raison."""
    exclus = {e["file"]: e["reason"] for e in excluded_files(depot(tmp_path), REPONSES)}
    assert set(exclus) == {"img/logo.svg", "README.md", ".gitignore", "package-lock.json"}
    assert exclus["img/logo.svg"].startswith("image")
    assert exclus["README.md"].startswith("documentation")
    assert exclus["package-lock.json"].startswith("lockfile")
    assert ".gitignore" in exclus[".gitignore"]


def test_fichiers_analyses_ou_dans_node_modules_ne_sont_pas_exclus(tmp_path):
    """Négatif : un fichier lu par la sécurité ou l'accessibilité n'est pas listé, ni node_modules."""
    fichiers = {e["file"] for e in excluded_files(depot(tmp_path), REPONSES)}
    assert not fichiers & {"index.html", "src/app.js", "style.css"}
    assert not any(f.startswith("node_modules/") for f in fichiers)


def test_mesure_green_it_seule_ne_compte_pas_comme_analyse(tmp_path):
    """Sans axe de contenu lancé, rien n'est listé (le statut des axes absents le signale déjà)."""
    assert excluded_files(depot(tmp_path), {"green-it": REPONSES["green-it"]}) == []
