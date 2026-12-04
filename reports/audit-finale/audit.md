# Audit de audit-finale

Rapport provisoire : findings non vérifiés.

## [green-it] [major] Boucle d'appel réseau répétitive
- Fichier : public/js/carte.js, ligne 7
- Problème : Le script appelle l'API toutes les 2 secondes pour mettre à jour l'état des places, générant un trafic réseau inutile et une surcharge serveur.
- Correction : Remplacer l'intervalle par un événement au clic ou une mise à jour déclenchée uniquement lors d'une modification détectée côté serveur.

## [green-it] [minor] Redondance de traitement client
- Fichier : public/js/carte.js, ligne 11
- Problème : Le code récupère et trie les éléments manuellement en fonction de l'index pour appliquer des classes CSS, ce qui est inefficace par rapport à une mise à jour directe via un framework.
- Correction : Utiliser le DOM API natif ou un framework pour mapper directement les données aux éléments sans tri manuel.

## [green-it] [minor] Rechargement complet après réservation
- Fichier : public/js/carte.js, ligne 18
- Problème : Le rechargement de la page après une réservation est coûteux en ressources et perturbe l'expérience utilisateur.
- Correction : Mettre à jour uniquement les éléments concernés (DOM) ou afficher un message de confirmation sans recharger la page.

## [green-it] [critical] Utilisation d'un algorithme de hachage cryptographique obsolète
- Fichier : routes/compte.js, ligne 8
- Problème : Le code utilise SHA-1 pour hacher les mots de passe, un algorithme considéré comme cryptographiquement obsolète et vulnérable aux attaques par collision.
- Correction : Remplacer immédiatement SHA-1 par bcrypt, scrypt ou Argon2 pour le hachage des mots de passe.

## [green-it] [critical] Évaluation dynamique de code dangereuse
- Fichier : routes/trajets.js, ligne 23
- Problème : L'utilisation de l'évaluation dynamique (`eval`) sur les entrées utilisateur permet l'exécution arbitraire de code.
- Correction : Remplacer `eval` par une validation stricte des expressions SQL ou une logique de filtrage sécurisée sans exécution dynamique.

## [green-it] [major] Boucle d'appels réseau non optimisée
- Fichier : routes/trajets.js, ligne 25
- Problème : La fonction `coordonnees` est appelée séquentiellement dans une boucle pour chaque trajet, créant des appels réseau imbriqués.
- Correction : Utiliser un appel asynchrone parallèle (ex: `Promise.all`) pour récupérer les coordonnées simultanément.

## [green-it] [minor] Image statique non optimisée
- Fichier : views/index.ejs, ligne 4
- Problème : L'image 'campus.png' est chargée en format PNG sans indication d'optimisation (WebP/AVIF) ni de compression explicite.
- Correction : Convertir l'image en format WebP ou AVIF et utiliser les attributs width/height.

## [green-it] [minor] Image dynamique non optimisée
- Fichier : views/index.ejs, ligne 25
- Problème : Les images d'avatar sont chargées sans format optimisé ni dimensions prédéfinies.
- Correction : Utiliser le format WebP et définir les attributs width/height pour chaque avatar.

## [green-it] [minor] Inclusion partielle non optimisée
- Fichier : views/index.ejs, ligne 1
- Problème : L'inclusion du fichier 'partials/entete' peut contenir des scripts ou polices tiers non analysés ici.
- Correction : Auditer le contenu de 'partials/entete' pour identifier et éliminer les scripts/polices inutiles.

## [green-it] [minor] Importation de polices tierces non essentielles
- Fichier : views/partials/entete.ejs, ligne 8
- Problème : L'utilisation de la bibliothèque Font Awesome via CDN ajoute un poids inutile au chargement initial si les icônes ne sont pas critiques pour le rendu visuel immédiat.
- Correction : Évaluer si ces icônes peuvent être remplacées par des caractères Unicode ou une solution plus légère, ou charger uniquement les icônes nécessaires.

## [green-it] [minor] Importation de scripts tiers non essentiels
- Fichier : views/partials/entete.ejs, ligne 10
- Problème : Le script Leaflet est chargé dans le `<head>`, ce qui bloque le rendu du document avant que la carte ne soit prête.
- Correction : Déplacer l'importation du script vers le corps (`<body>`) ou utiliser une version asynchrone pour éviter le blocage.

## [green-it] [minor] Importation de CSS tiers non essentiels
- Fichier : views/partials/entete.ejs, ligne 7
- Problème : Le CSS de Leaflet est chargé dans le `<head>`, ce qui peut ralentir le premier rendu du page.
- Correction : Décaler le chargement du CSS vers le corps ou utiliser une technique de préchargement si la carte est indispensable au début.

## [green-it] [minor] Script tiers non optimisé dans le pied de page
- Fichier : views/partials/pied.ejs, ligne 4
- Problème : Un script externe est chargé dans le footer, ce qui peut ralentir le chargement initial de la page.
- Correction : Évaluer si le script est nécessaire dans le footer et envisager son chargement différé ou asynchrone.

## [green-it] [minor] Image sans attribut alt vide
- Fichier : views/trajet.ejs, ligne 4
- Problème : L'attribut alt est vide, ce qui peut nuire à l'accessibilité et au référencement.
- Correction : Ajouter un texte alternatif descriptif ou supprimer l'image si elle n'est pas essentielle.

## [green-it] [major] Script externe non identifié
- Fichier : views/trajet.ejs, ligne 14
- Problème : L'événement onclick appelle une fonction 'reserver' non définie dans le fichier, suggérant un script externe ou manquant.
- Correction : Vérifier l'existence du script 'reserver' et déplacer la logique hors de l'événement onclick pour éviter le rechargement de page.

## [green-it] [minor] Iframe externe potentiellement superflu
- Fichier : views/trajet.ejs, ligne 16
- Problème : L'iframe charge une page externe (OpenStreetMap) qui peut entraîner des requêtes réseau supplémentaires et un temps de chargement.
- Correction : Utiliser une API de cartes plus légère ou afficher les coordonnées directement si possible.

## Erreurs et limites

- green-it : routes/trajets.js : réponse incomplète du modèle écartée
- Validation des preuves non disponible
