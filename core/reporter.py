"""Reporter : génère les rapports Markdown et JSON à partir des findings validés.

Responsable : Membre 2 (tâches T17 et T18).
Références : specs/Plan.md §6G, specs/spec.md US5, constitution articles 6, 7 et 9.
"""

from pathlib import Path


def write_report(repo: Path, findings: list, coverage: dict, output: Path) -> None:
    """Écrit findings.json, coverage.json et audit.md dans le dossier de sortie.

    Paramètres :
        repo : chemin vers la racine du dépôt cible (pour le nom et le commit audités).
        findings : findings validés par validate().
        coverage : couverture par axe, limites, erreurs et non-applicabilité.
        output : dossier de sortie, toujours sous reports/.

    Retourne :
        Rien. Les fichiers sont écrits uniquement dans reports/.

    Règles : mise en forme des seuls résultats validés, sans ajout du LLM ;
    secrets masqués ; sections Limites, Erreurs et Non-applicabilité
    toujours présentes.
    """
    # TODO (T17) : générer findings.json, coverage.json et audit.md.
    # TODO (T18) : masquage des secrets, sections Limites, Erreurs et Non-applicabilité.
    raise NotImplementedError("write_report() : à implémenter (T17)")
