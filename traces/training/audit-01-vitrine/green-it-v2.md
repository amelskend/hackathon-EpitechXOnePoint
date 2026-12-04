# Audit de audit-01-vitrine : green-it v2

Rapport provisoire : findings non vérifiés.

## [green-it] [minor] Carrousel préchargeant toutes les images au démarrage
- Fichier : js/ancien-carrousel.js, ligne 9
- Problème : Le script précharge l'intégralité de la liste des images en mémoire lors du démarrage.
- Correction : Préférez un chargement différé ou à la demande pour réduire la charge initiale.

## [green-it] [minor] Boucle de rafraîchissement constante
- Fichier : js/ancien-carrousel.js, ligne 27
- Problème : L'utilisation d'un intervalle perpétuel rafraîchit le DOM même si l'utilisateur ne regarde pas le carrousel.
- Correction : Implémentez un chargement à la demande ou une pause automatique au défilement.

## [green-it] [critical] Configuration d'API non sécurisée
- Fichier : js/config.js, ligne 4
- Problème : Les clés API (Google Maps, Brevo) sont exposées en clair dans le code source.
- Correction : Utiliser des variables d'environnement ou un service de gestion de secrets.

## [green-it] [minor] Requête réseau non optimisée
- Fichier : js/inscription.js, ligne 25
- Problème : La requête POST est envoyée sans indication de pagination ou de traitement asynchrone complexe.
- Correction : Aucune action immédiate requise car le code respecte les critères de vérification.

## [green-it] [major] Rafraîchissement périodique des scores
- Fichier : js/main.js, ligne 104
- Problème : Le rafraîchissement des scores en direct est exécuté de manière répétitive via une boucle.
- Correction : Remplacer l'intervalle par un chargement à la demande ou un WebSockets.

## [green-it] [major] Requête API non paginée
- Fichier : js/main.js, ligne 33
- Problème : La récupération des actualités ne spécifie pas de pagination ni de limite.
- Correction : Ajouter des paramètres de pagination (offset, limit) aux appels API.

## [green-it] [minor] Utilisation d'une bibliothèque tierce non vérifiée
- Fichier : js/main.js, ligne 67
- Problème : L'utilisation de jQuery pour le carrousel reste à vérifier par rapport aux alternatives natives.
- Correction : Vérifier la nécessité de jQuery et privilégier les solutions natives si possible.

## [green-it] [major] Polices tierces non optimisées
- Fichier : contact.html, ligne 7
- Problème : Le chargement de multiples familles de polices avec une large gamme de graisses via Google Fonts augmente inutilement le poids des ressources.
- Correction : Réduire l'ensemble des familles de polices et limiter les variations de graisses aux seules nécessaires.

## [green-it] [minor] Images sans dimensions prédéfinies
- Fichier : contact.html, ligne 34
- Problème : Bien que des dimensions soient présentes, l'absence de balises width/height dans les attributs src ou meta pour le rendu initial peut entraîner un reflow inefficace et une requête réseau supplémentaire.
- Correction : Vérifier si des balises width/height supplémentaires sont nécessaires ou si le rendu initial peut être optimisé.

## [green-it] [major] Images PNG au lieu de WebP/AVIF
- Fichier : galerie.html, ligne 28
- Problème : Les images de la galerie sont au format PNG lourd sans indication de dimensions, ce qui augmente inutilement le poids des ressources.
- Correction : Convertir les images en WebP ou AVIF et ajouter les attributs width/height pour éviter le layout shift.

## [green-it] [major] Polices Google Fonts non optimisées
- Fichier : galerie.html, ligne 7
- Problème : Le chargement de multiples familles de polices avec une large gamme de graisses via Google Fonts génère un volume de données excessif.
- Correction : Réduire le nombre de polices et limiter les variations de poids aux seules nécessaires au design.

## [green-it] [minor] Images sans dimensions définies
- Fichier : galerie.html, ligne 28
- Problème : L'absence d'attributs width/height sur les images provoque des reflows inutiles au chargement.
- Correction : Ajouter les attributs width et height aux balises img pour prédire la taille des éléments.

## [green-it] [major] Polices de caractères tierces non optimisées
- Fichier : index.html, ligne 7
- Problème : Chargement de multiples familles de polices et de nombreuses graisses via Google Fonts, augmentant le poids des ressources.
- Correction : Réduire le nombre de polices et sélectionner uniquement les graisses essentielles pour l'interface.

## [green-it] [major] Bibliothèques JavaScript tierces non nécessaires
- Fichier : index.html, ligne 11
- Problème : Inclusion de jQuery, Bootstrap, Lodash et Moment.js via CDN alors que leur utilité réelle dans le code n'est pas vérifiée.
- Correction : Vérifier l'utilisation de ces librairies ; si elles ne sont pas critiques, les remplacer ou charger uniquement à la demande.

## [green-it] [minor] Absence de pagination explicite dans le rendu des données
- Fichier : index.html, ligne 55
- Problème : Le conteneur d'actualité n'est pas protégé par une limite de nombre d'éléments ou un mécanisme de pagination.
- Correction : Implémenter une pagination côté serveur ou client pour limiter le volume de données affichées simultanément.

## [green-it] [major] Chargement de jQuery et Moment.js non essentiels
- Fichier : inscription.html, ligne 10
- Problème : Les scripts jQuery et Moment.js sont chargés globalement sans indication d'utilisation dans le code visible.
- Correction : Vérifier si ces bibliothèques sont réellement utilisées dans inscription.js avant de les supprimer ou mettre en différé.

## [green-it] [major] Chargement de Bootstrap 3.3.7 obsolète
- Fichier : inscription.html, ligne 8
- Problème : Bootstrap 3.3.7 est une version très ancienne (2014) qui ne supporte plus les dernières fonctionnalités CSS et peut être remplacée par des classes personnalisées.
- Correction : Remplacer Bootstrap par du CSS personnalisé ou une version plus récente si nécessaire.

## [green-it] [minor] Polices Google Fonts chargées sans dimension
- Fichier : inscription.html, ligne 7
- Problème : Les polices sont chargées avec des gammes de poids très larges (ex: 100..900) sans spécification de dimensions, ce qui peut entraîner un téléchargement excessif.
- Correction : Réduire les gammes de poids et ajouter des attributs width/height pour limiter le chargement.

## Erreurs et limites

- green-it : css/style.css : réponse incomplète du modèle écartée
- green-it : css/style.css : réponse incomplète du modèle écartée
- green-it : css/style.css : réponse incomplète du modèle écartée
- green-it : css/style.css : réponse incomplète du modèle écartée
- green-it : css/style.css : réponse incomplète du modèle écartée
- green-it : css/style.css : réponse incomplète du modèle écartée
- green-it : css/style.css : réponse incomplète du modèle écartée
- green-it : css/style.css : réponse incomplète du modèle écartée
- green-it : css/style.css : réponse incomplète du modèle écartée
- Validation des preuves non disponible
