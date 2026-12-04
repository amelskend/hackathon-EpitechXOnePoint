# Audit de audit-01-vitrine : green-it v1

Rapport provisoire : findings non vérifiés.

## [green-it] [minor] Rechargement des images à chaque passage
- Fichier : js/ancien-carrousel.js, ligne 29
- Problème : L'image est rechargée et réinjectée dans le DOM à chaque itération du minuteur.
- Correction : Utiliser l'attribut src sur la balise image existante au lieu de créer un nouvel élément.

## [green-it] [minor] Requête réseau non optimisée
- Fichier : js/inscription.js, ligne 25
- Problème : La requête POST est envoyée sans pagination ni limite de traitement, ce qui peut entraîner un traitement coûteux si le volume de données est élevé.
- Correction : Vérifier si une pagination ou une limitation de taille des données est nécessaire avant l'envoi.

## [green-it] [major] Rafraîchissement des scores en boucle
- Fichier : js/main.js, ligne 104
- Problème : Le rafraîchissement des scores est exécuté périodiquement via setInterval, générant des requêtes réseau répétées inutiles.
- Correction : Remplacer l'intervalle par un chargement à la demande ou une mise à jour différée.

## [green-it] [major] Polices de caractères tierces non optimisées
- Fichier : contact.html, ligne 7
- Problème : Le chargement de multiples familles de polices avec une large gamme de graisses via Google Fonts augmente le poids des ressources et le temps de rendu.
- Correction : Réduire le nombre de polices et limiter les variations de graisses aux seules nécessaires au design.

## [green-it] [minor] Image logo sans dimensions prédéfinies
- Fichier : contact.html, ligne 12
- Problème : L'absence d'attributs width et height dans l'image logo empêche le navigateur de précharger la taille exacte.
- Correction : Ajouter les attributs width et height pour faciliter le rendu initial.

## [green-it] [minor] Format d'image potentiellement lourd
- Fichier : contact.html, ligne 12
- Problème : L'utilisation du format PNG pour le logo n'est pas optimale si l'image contient peu de couleurs ou de transparence.
- Correction : Vérifier le format réel et envisager un format plus léger adapté au contenu visuel.

## [green-it] [major] Polices de caractères tierces non optimisées
- Fichier : galerie.html, ligne 7
- Problème : Le fichier charge quatre familles de polices avec un large éventail de graisses, ce qui génère un poids de ressources inutilement élevé.
- Correction : Réduire le nombre de polices et limiter les variations de graisses aux seules nécessaires au design.

## [green-it] [minor] Images au format PNG sans dimensions
- Fichier : galerie.html, ligne 28
- Problème : Les images sont au format PNG (souvent lourd) et n'ont pas de dimensions prédéfinies, ce qui peut entraîner un chargement inefficace.
- Correction : Convertir en WebP/AVIF et ajouter des attributs width/height pour optimiser le rendu.

## [green-it] [major] Chargement de jQuery non nécessaire
- Fichier : index.html, ligne 11
- Problème : jQuery est inclus dans le code mais n'est pas utilisé par les scripts locaux ni par Bootstrap 3.
- Correction : Supprimer l'inclusion de jQuery si aucune fonctionnalité ne dépend de lui.

## [green-it] [major] Polices Google Fonts trop lourdes
- Fichier : index.html, ligne 8
- Problème : La requête charge des gammes de poids très larges (ex: 100..900) pour plusieurs polices, générant un fichier CSS volumineux.
- Correction : Réduire les gammes de poids aux seules valeurs utilisées dans le projet.

## [green-it] [minor] Script Bootstrap 3 non optimisé
- Fichier : index.html, ligne 12
- Problème : Bootstrap 3 est une version très ancienne et non maintenue, souvent remplacée par des versions plus légères.
- Correction : Vérifier si le projet peut migrer vers Bootstrap 4/5 ou une version compatible avec jQuery supprimé.

## [green-it] [major] Chargement de jQuery et Moment.js non essentiels
- Fichier : inscription.html, ligne 10
- Problème : Les scripts jQuery et Moment.js sont chargés globalement sans indication d'utilisation critique dans le code visible.
- Correction : Vérifier si ces bibliothèques sont réellement utilisées par inscription.js avant de les supprimer ou charger à la demande.

## [green-it] [major] Chargement de Bootstrap 3.3.7 obsolète
- Fichier : inscription.html, ligne 8
- Problème : Bootstrap 3.3.7 est une version très ancienne (2014) qui ne supporte plus les dernières fonctionnalités modernes.
- Correction : Remplacer par une version récente de Bootstrap ou un framework alternatif léger si le design le permet.

## [green-it] [minor] Polices Google Fonts multiples potentiellement lourdes
- Fichier : inscription.html, ligne 7
- Problème : Le chargement de 4 familles avec une large plage de graisses (ex: 100..900) peut générer un volume de données important.
- Correction : Réduire le nombre de familles ou limiter les plages de poids aux seules graisses utilisées dans le CSS local.

## Erreurs et limites

- green-it : galerie.html : réponse incomplète du modèle écartée
- Validation des preuves non disponible
