# Journal des améliorations

Une ligne par amélioration générique (specs/Plan.md §8, constitution article 8).
Aucune règle ne doit citer un chemin ni une réponse propre aux dépôts évalués.

| Date/heure | Dépôt d'entraînement | Erreur observée | Cause | Règle modifiée | Test ajouté | Résultat avant/après | Commit |
|---|---|---|---|---|---|---|---|
| 04/12 15h17 | Green IT : audit-00, audit-01 | Aucun constat de poids mesuré dans les entraînements v1 et v2 | Le modèle ne lit que du texte : la taille des fichiers n'était pas mesurée | `tools/green_tools.py` : mesure Python avec seuils par type de fichier | `tests/test_green_tools.py` (ajouté après coup, 4 cas réussis) | Avant : 0 constat mesuré. Après : 4 images lourdes mesurées sur audit-finale (`green-it-v1.json`) | `51e711c` |
| 04/12 vers 15h40 | Green IT : audit-05-piscine (observation initiale sur audit-00 et audit-01) | Affirmations non prouvées, constats hors axe, recommandations inadaptées, doublons | Consignes trop permissives | `.opencode/agents/green-it.md` : 5 règles (preuve citée, aucun constat sans action, hors sécurité, recommandation adaptée, regroupement) | Aucun test automatique (comportement du modèle) | **Non concluant** : 6 constats avant, 1 après. Les 5 constats disparus n'ont pas été vérifiés dans le code. Sur audit-finale, des constats de sécurité restent présents | `47ae3db` |

### Axes d'amélioration restants (Green IT)

1. Détecter en Python les images sans dimensions, les polices tierces et les rafraîchissements périodiques, puis laisser le modèle confirmer ou contester.
2. Dédupliquer les constats répétés dans un fichier ou entre les pages.
3. Vérifier que la preuve citée existe et écarter les constats hors de l'axe.

## Décisions

| Date/heure | Décision | Mesure qui la justifie |
|---|---|---|
| | D1 : OpenCode ou API Ollama directe | TODO (T00) : durée et qualité du JSON mesurées |
