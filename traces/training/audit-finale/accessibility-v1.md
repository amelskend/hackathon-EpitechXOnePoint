# Audit de audit-finale : accessibility v1

Rapport provisoire : findings non vérifiés.

## [accessibility] [minor] Le champ de recherche n’a qu’un placeholder pour étiquette
- Fichier : views/index.ejs, ligne 9
- Problème : L’indication « Ville de départ » figure uniquement dans le placeholder. Aucun libellé persistant n’est associé au champ.
- Correction : Associer au champ une étiquette visible « Ville de départ ».

## [accessibility] [major] La liste de filtres n’a pas d’étiquette
- Fichier : views/index.ejs, ligne 10
- Problème : Le menu de sélection n’a ni label associé, ni aria-label, ni aria-labelledby, ni title. Les options décrivent les choix, mais ne nomment pas le champ.
- Correction : Ajouter une étiquette visible « Filtrer les trajets » et l’associer à la liste.

## [accessibility] [major] Les avatars de la liste de trajets n’ont pas d’attribut alt
- Fichier : views/index.ejs, ligne 25
- Problème : L’image est générée sans attribut alt ni indication explicite qu’elle doit être ignorée. Le prénom du conducteur figure déjà dans les détails du trajet.
- Correction : Ajouter alt="" si l’avatar est décoratif. S’il apporte une information absente du texte adjacent, fournir une alternative qui restitue cette information.

## [accessibility] [minor] La liste des trajets saute du niveau de titre h1 à h3
- Fichier : views/index.ejs, ligne 27
- Problème : Lorsqu’au moins un trajet est affiché, son titre h3 succède au titre h1 de la page sans titre h2 intermédiaire. Le h2 « Se connecter » arrive après la liste.
- Correction : Ajouter un h2 avant la liste, puis conserver les h3 pour les titres des trajets.

## [accessibility] [minor] La langue du document n’est pas déclarée
- Fichier : views/partials/entete.ejs, ligne 2
- Problème : La balise html de l’en-tête partagé par les deux vues ne porte pas d’attribut lang, alors que le contenu principal est en français.
- Correction : Déclarer le français sur la balise html de l’en-tête partagé.

## [accessibility] [minor] Le lien de navigation vers l’accueil n’a pas d’intitulé
- Fichier : views/partials/entete.ejs, ligne 16
- Problème : Le lien ne contient qu’une icône de voiture fournie par une police. Le balisage ne fournit aucun texte ni attribut donnant le nom de la destination.
- Correction : Nommer le lien « Accueil » et masquer l’icône décorative aux technologies d’assistance.

## [accessibility] [minor] Le lien de navigation vers le compte n’a pas d’intitulé
- Fichier : views/partials/entete.ejs, ligne 17
- Problème : Le lien ne contient qu’une icône de profil fournie par une police. Aucun texte ni attribut ne nomme la destination.
- Correction : Nommer le lien « Mon compte » et masquer l’icône décorative aux technologies d’assistance.

## [accessibility] [major] La carte intégrée n’a pas de titre
- Fichier : views/trajet.ejs, ligne 16
- Problème : L’iframe OpenStreetMap ne comporte pas d’attribut title pour identifier son contenu.
- Correction : Ajouter à l’iframe un titre qui décrit la zone représentée.

## Erreurs et limites

- Aucun scanner d’accessibilité ni outil Python de mesure du contraste n’était disponible parmi les outils autorisés. Les constats ont été vérifiés par lecture du code uniquement.
- Analyse statique limitée aux règles du catalogue. Le rendu réel, l’arbre d’accessibilité, la navigation au clavier, le comportement JavaScript et le contenu du cadre externe n’ont pas été testés.
- La visibilité effective du focus n’a pas été vérifiée : public/css/style.css, lignes 73–77, supprime le contour pour button:focus, .bouton:focus et a:focus. Le catalogue ne prévoit pas de règle dédiée au focus visible.
- Contraste non calculé. Paire à transmettre à un outil Python : public/css/style.css, .bouton, fond #8bc34a déclaré avec background (ligne 68) et texte #fff (ligne 69).
- Autres couleurs relevées dans public/css/style.css, sans paire textuelle autonome dans le même sélecteur : body, texte #222 (ligne 4), fond non déclaré ; .details, texte #a8a8a8 (ligne 45), fond non déclaré ; .entete nav a, icônes #fff (ligne 16) sur le fond #2e7d32 de .entete (ligne 12), à vérifier sur le rendu.
- Couleurs non textuelles non évaluées au titre du contraste du texte : public/css/style.css, .trajet, bordure #eee (ligne 35) ; .place.libre, fond #4caf50 (ligne 58) ; .place.prise, fond #e53935 (ligne 62) ; .message-erreur, fond #e53935 (ligne 81).
