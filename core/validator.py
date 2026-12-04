"""Validator : contrôle déterministe des findings renvoyés par les agents.

Responsable : Membre 1 (tâche T15, puis T29 et T32).
Références : specs/Plan.md §6F, specs/spec.md US4 et US8, constitution articles 1, 3 et 4.
"""

from pathlib import Path


def validate(repo: Path, findings: list) -> list:
    """Vérifie les findings et ne garde que ceux dont la preuve est réelle.

    Paramètres :
        repo : chemin vers la racine du dépôt cible.
        findings : findings bruts des trois agents.

    Retourne :
        La liste des findings validés et dédupliqués, chacun avec un
        identifiant unique. Les findings rejetés et leur motif doivent
        rester disponibles pour les métriques du rapport.

    Contrôles : schéma JSON, chemin dans le dépôt, fichier et lignes
    existants, extrait concordant, mesures réelles pour les assets,
    références issues du catalogue ou d'OSV (sinon null), déduplication.
    """
    # TODO (T15) : validation par schéma, contrôle des chemins, lignes et
    # extraits, déduplication, attribution des identifiants, motifs de rejet.
    # TODO (T29) : références limitées au catalogue knowledge/ et à OSV.
    raise NotImplementedError("validate() : à implémenter (T15)")
