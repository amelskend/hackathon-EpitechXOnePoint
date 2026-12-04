# Audit de audit-finale : green-it v1

Rapport provisoire : findings non vérifiés.

## [green-it] [major] Image trop lourd(e) : 1104 Ko
- Fichier : public/img/avatars/membre-1.png, ligne None
- Problème : Taille mesurée : 1104901 octets, seuil retenu : 200000 octets. L'usage réel du fichier reste à vérifier.
- Correction : Redimensionner, compresser et utiliser WebP ou AVIF.

## [green-it] [major] Image trop lourd(e) : 1278 Ko
- Fichier : public/img/avatars/membre-2.png, ligne None
- Problème : Taille mesurée : 1278621 octets, seuil retenu : 200000 octets. L'usage réel du fichier reste à vérifier.
- Correction : Redimensionner, compresser et utiliser WebP ou AVIF.

## [green-it] [minor] Image trop lourd(e) : 860 Ko
- Fichier : public/img/avatars/membre-3.png, ligne None
- Problème : Taille mesurée : 860522 octets, seuil retenu : 200000 octets. L'usage réel du fichier reste à vérifier.
- Correction : Redimensionner, compresser et utiliser WebP ou AVIF.

## [green-it] [major] Image trop lourd(e) : 3408 Ko
- Fichier : public/img/campus.png, ligne None
- Problème : Taille mesurée : 3408485 octets, seuil retenu : 200000 octets. L'usage réel du fichier reste à vérifier.
- Correction : Redimensionner, compresser et utiliser WebP ou AVIF.

## [green-it] [major] Boucle de rafraîchissement inutiles
- Fichier : public/js/carte.js, ligne 7
- Problème : La fonction setInterval déclenche une requête réseau toutes les 2 secondes pour rafraîchir l'état des places.
- Correction : Remplacer la boucle par un chargement à la demande ou mettre en place du polling asynchrone.

## [green-it] [critical] Hachage du mot de passe avec SHA-1
- Fichier : routes/compte.js, ligne 8
- Problème : Utilisation d'un algorithme de hachage obsolète et cryptographiquement faible (SHA-1) pour le stockage des mots de passe.
- Correction : Remplacer SHA-1 par un algorithme adapté au hachage de mot de passe comme bcrypt, scrypt ou Argon2.

## [green-it] [major] Requête réseau par trajet dans une boucle
- Fichier : routes/trajets.js, ligne 25
- Problème : Chaque trajet récupère des coordonnées via une requête réseau externe, multipliant le coût de latence par le nombre d'éléments.
- Correction : Implémenter un appel unique aux API de géocodage ou utiliser des données pré-calculées.

## [green-it] [minor] Évaluation dynamique du filtre
- Fichier : routes/trajets.js, ligne 23
- Problème : L'utilisation de l'évaluation dynamique (`eval`) sur les requêtes utilisateur introduit des risques et une complexité de traitement inutile.
- Correction : Remplacer `eval` par une validation stricte ou une expression régulière sécurisée.

## [green-it] [minor] Traitement côté serveur des commentaires
- Fichier : routes/trajets.js, ligne 38
- Problème : La récupération des commentaires est effectuée à chaque rendu de la page, même si le contenu ne change pas souvent.
- Correction : Mettre en place un cache pour les données statiques comme les commentaires.

## [green-it] [minor] Image sans dimensions ni format optimisé
- Fichier : views/index.ejs, ligne 4
- Problème : L'image est chargée en PNG sans attributs width/height définis.
- Correction : Ajouter des dimensions (width/height) et convertir vers WebP ou AVIF.

## [green-it] [minor] Images sans dimensions ni format optimisé
- Fichier : views/index.ejs, ligne 25
- Problème : Les avatars sont chargés sans dimensions ni format optimisé.
- Correction : Ajouter des dimensions (width/height) et convertir vers WebP ou AVIF.

## [green-it] [minor] Polices tierces non vérifiées
- Fichier : views/partials/entete.ejs, ligne 8
- Problème : Le chargement de la bibliothèque Font Awesome est présent mais son utilité réelle dans le projet n'a pas été vérifiée.
- Correction : Vérifier l'utilisation des classes FontAwesome avant d'ajouter un finding.

## [green-it] [minor] Images sans dimensions définies
- Fichier : views/partials/entete.ejs, ligne 14
- Problème : L'image logo manque des attributs width et height, ce qui peut entraîner un rendu incorrect ou une surcharge de calcul.
- Correction : Ajouter les attributs width="150" height="36" comme dans la ligne suivante.

## [green-it] [minor] Script tiers potentiellement superflu
- Fichier : views/partials/pied.ejs, ligne 4
- Problème : Le script carte.js est chargé dans le pied de page sans indication d'usage spécifique sur cette section.
- Correction : Vérifier l'utilité du script sur ce contexte avant de le charger.

## [green-it] [minor] Image sans dimensions définies
- Fichier : views/trajet.ejs, ligne 16
- Problème : L'image dans l'iframe n'a pas de dimensions explicites (width/height) définies dans le code source.
- Correction : Ajouter des attributs width et height explicites pour éviter le recalcul dynamique.

## Erreurs et limites

- OpenCode non utilisé (trop lent) : appel direct à Ollama en local
- Validation des preuves non disponible : findings non vérifiés
