"""Runner : lance un agent d'audit sur un axe et récupère sa réponse JSON.

Responsable : Membre 3 (tâche T13).
Références : specs/Plan.md §6D, specs/spec.md US7, constitution articles 2, 5 et 10.
Le mode d'exécution (OpenCode ou API Ollama directe) dépend de la décision D1 de 11h15.
"""

from pathlib import Path


def run_agent(axis: str, repo: Path, inventory: dict) -> dict:
    """Lance l'agent d'un axe sur le dépôt cible et renvoie sa réponse.

    Paramètres :
        axis : "security", "accessibility" ou "green-it".
        repo : chemin vers la racine du dépôt cible.
        inventory : inventaire produit par explore().

    Retourne :
        Un dictionnaire conforme à $defs/agent_response de
        schemas/finding.schema.json : findings, analyzed_files,
        limitations, errors. Une panne (timeout, JSON invalide) est
        ajoutée dans errors, jamais traduite par une liste vide.

    Règles : subprocess avec une liste d'arguments uniquement (jamais de
    shell), timeout configurable, sauvegarde partielle après chaque axe,
    modèle local uniquement.
    """
    # TODO (T13) : mode OpenCode (shutil.which, extraction du JSON métier)
    # ou mode API Ollama (un fichier et une catégorie par appel, think=False,
    # format json, consignes lues dans .opencode/agents/*.md) selon D1.
    raise NotImplementedError("run_agent() : à implémenter (T13)")
