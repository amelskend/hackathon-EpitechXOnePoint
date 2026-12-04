"""Point d'entrée CLI d'AuditAI.

Responsable : Membre 3 (tâche T14).
Contrat CLI (specs/Plan.md §7) : python main.py --repo targets/<depot> [--axis <axe>]
Enchaînement prévu : explore() -> run_agent() pour chaque axe -> validate() -> write_report().
"""

import sys


def main(argv: list[str] | None = None) -> int:
    """Lance un audit complet du dépôt passé avec --repo.

    Paramètres :
        argv : arguments de la ligne de commande (sys.argv[1:] par défaut).

    Retourne :
        Le code retour du processus : 0 si l'audit s'est terminé, non nul
        en cas d'erreur fatale (specs/spec.md US1).
    """
    # TODO (T14) : analyser --repo et --axis, appeler explore, run_agent,
    # validate et write_report, et écrire dans reports/<depot>/.
    raise NotImplementedError("main() : à implémenter (T14)")


if __name__ == "__main__":
    sys.exit(main())
