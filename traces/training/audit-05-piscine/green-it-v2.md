# Audit de audit-05-piscine : green-it v2

Rapport provisoire : findings non vérifiés.

## [green-it] [major] Boucle de rafraîchissement inutiles
- Fichier : public/js/app.js, ligne 58
- Problème : Le script appelle périodiquement l'API d'affluence toutes les minutes sans indication de nécessité réelle.
- Correction : Supprimer la boucle setInterval si le rafraîchissement n'est pas critique ou implémenter un chargement à la demande.

## Erreurs et limites

- OpenCode non utilisé (trop lent) : appel direct à Ollama en local
- Validation des preuves non disponible : findings non vérifiés
