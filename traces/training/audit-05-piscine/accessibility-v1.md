# Audit de audit-05-piscine : accessibility v1

Rapport provisoire : findings non vérifiés.

## [accessibility] [major] Plan d’accès sans alternative textuelle
- Fichier : public/index.html, ligne 68
- Problème : L’image n’a pas d’attribut alt. Le SVG représente la piscine et l’arrêt de bus de part et d’autre d’un carrefour. Le texte voisin donne l’adresse et les lignes de bus, mais ne décrit pas cette disposition.
- Correction : Ajouter un attribut alt qui décrit la position relative de la piscine et de l’arrêt telle qu’elle apparaît sur le plan.

## Erreurs et limites

- Analyse statique en lecture seule : aucun scanner exécutable n’était disponible parmi les outils autorisés. Le rendu réel, la visibilité effective du focus, l’ordre de navigation et le comportement JavaScript en situation n’ont pas été testés.
- La page connexion.html, ciblée en public/js/app.js:42, n’apparaît pas dans l’inventaire des interfaces. Le parcours de connexion n’a pas pu être vérifié.
- Contraste non calculé : aucune règle CSS ne fixe à la fois la couleur du texte et celle du fond en dur. Relevés pour mesure Python dans public/css/style.css : :root, lignes 2–4, --bleu #0b4f7c, --texte #1c1c1c, --fond #ffffff ; body, lignes 10–11, texte var(--texte) et fond var(--fond) ; a, ligne 16, texte var(--bleu) sur fond non défini dans cette règle ; .lien-evitement:focus, ligne 33, fond var(--fond), texte issu de a ; .entete, ligne 54, fond var(--bleu), et .entete a, ligne 58, texte #fff ; .creneau button, lignes 100–101, fond var(--fond) et texte var(--bleu) ; .pied, ligne 108, texte #4a4a4a sur fond non défini dans cette règle.
