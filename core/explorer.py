"""Explorer : inventaire et priorisation des fichiers du dépôt cible.

Responsable : Membre 3 (tâche T10).
Références : specs/Plan.md §6A, specs/spec.md US3, constitution articles 5 et 8.
"""

from pathlib import Path


def explore(repo: Path) -> dict:
    """Construit l'inventaire priorisé du dépôt cible.

    Paramètres :
        repo : chemin vers la racine du dépôt cible (dans targets/).

    Retourne :
        Un dictionnaire d'inventaire : fichiers versionnés classés (code source,
        templates, ressources binaires, code généré), extensions, tailles,
        manifests, configurations, et la liste des fichiers non analysés avec
        la raison de chaque exclusion.

    Règles : lecture seule, aucun lien symbolique suivi hors du dépôt,
    .git/ et node_modules/ non lus en profondeur, dist/ jamais signalé
    par principe comme un défaut.
    """
    # TODO (T10) : inventaire via `git ls-files -z`, classement, priorisation,
    # budget de taille par fichier, traçage des exclusions.
    raise NotImplementedError("explore() : à implémenter (T10)")
