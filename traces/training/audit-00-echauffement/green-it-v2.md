# Audit de audit-00-echauffement : green-it v2

Rapport provisoire : findings non vérifiés.

## [green-it] [major] Boucle de rafraîchissement inutiles
- Fichier : script.js, ligne 59
- Problème : Le script appelle une fonction fetch à chaque seconde pour récupérer des données statiques.
- Correction : Supprimer l'appel setInterval car les horaires ne changent pas en temps réel.

## [green-it] [major] Chargement répétitif d'une API externe
- Fichier : script.js, ligne 28
- Problème : La requête réseau est exécutée à chaque cycle de la boucle précédente, sans mécanisme de cache.
- Correction : Utiliser les données statiques HORAIRES ou implémenter un cache côté client.

## [green-it] [minor] Script Google Maps chargé dynamiquement
- Fichier : script.js, ligne 40
- Problème : Le script de l'API Google Maps est injecté dynamiquement au lieu d'être inclus statiquement.
- Correction : Inclure le script de l'API dans le fichier HTML ou utiliser un module ES6 moderne.

## [green-it] [major] Charge de polices Google Fonts non optimisée
- Fichier : index.html, ligne 7
- Problème : Le fichier charge une grande variété de graisses et de familles de polices via Google Fonts, augmentant le poids des ressources.
- Correction : Réduire le nombre de graisses ou utiliser un service d'auto-hébergement de polices (ex: Google Fonts CDN optimisé) avec une liste de graisses restreinte.

## [green-it] [minor] Inclusion de jQuery via CDN
- Fichier : index.html, ligne 9
- Problème : L'utilisation de jQuery depuis un CDN ajoute une dépendance externe qui peut être superflue si le projet ne l'utilise pas intensément.
- Correction : Vérifier si jQuery est effectivement utilisé dans script.js ; sinon, retirer cette dépendance ou remplacer par une alternative légère (ex: Vanilla JS).

## [green-it] [minor] Absence de dimensions sur les images
- Fichier : index.html, ligne 13
- Problème : L'image logo.png n'a pas d'attributs width ou height définis, ce qui peut entraîner un rendu inefficace et une requête réseau supplémentaire pour déterminer les dimensions.
- Correction : Ajouter les attributs width et height aux balises img ou utiliser des formats d'images optimisés (WebP/AVIF) avec des dimensions prédéfinies.

## Erreurs et limites

- Validation des preuves non disponible
