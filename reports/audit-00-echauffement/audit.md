# Audit de audit-00-echauffement

Rapport provisoire : findings non vérifiés.

## [green-it] [major] Boucle d'appel réseau répétée
- Fichier : script.js, ligne 59
- Problème : La fonction rafraichirStatut effectue un appel réseau (fetch) à chaque seconde via une boucle setInterval.
- Correction : Supprimer la boucle setInterval et charger les horaires uniquement au besoin ou lors du chargement initial.

## [green-it] [minor] Redondance de traitement côté serveur
- Fichier : script.js, ligne 17
- Problème : La fonction afficherHoraires est appelée immédiatement à la ligne 57, créant une redondance avec le chargement initial de rafraichirStatut.
- Correction : Supprimer l'appel afficherHoraires() si les horaires sont déjà disponibles via JSON, ou inverser l'ordre d'exécution.

## [green-it] [minor] Injection potentielle dans l'URL
- Fichier : script.js, ligne 9
- Problème : L'utilisation directe de la valeur récupérée depuis l'URL dans le contenu HTML peut entraîner des injections XSS si le paramètre n'est pas validé.
- Correction : Valider et échapper les caractères spéciaux avant d'insérer la valeur dans le HTML.

## [green-it] [major] Importation de jQuery via CDN
- Fichier : index.html, ligne 9
- Problème : L'utilisation de jQuery via un CDN ajoute une dépendance externe non nécessaire si le projet ne l'utilise pas explicitement, augmentant le poids des ressources et la surface d'attaque.
- Correction : Supprimer jQuery si son utilisation n'est pas vérifiée dans script.js. Si nécessaire, utiliser une version minifiée ou locale.

## [green-it] [major] Importation de polices Google Fonts
- Fichier : index.html, ligne 7
- Problème : L'importation de multiples polices avec une large gamme de poids (100 à 900) via Google Fonts génère un volume important de données à télécharger.
- Correction : Réduire le nombre de polices et limiter les poids utilisés pour ne garder que ceux essentiels au design.

## [green-it] [minor] Script JavaScript externe non optimisé
- Fichier : index.html, ligne 64
- Problème : L'importation d'un fichier JavaScript externe peut entraîner un blocage du rendu initial (render-blocking) si le script n'est pas marqué comme asynchrone ou différé.
- Correction : Ajouter async ou defer à la balise <script> pour éviter le blocage du rendu.

## Erreurs et limites

- Validation des preuves non disponible
