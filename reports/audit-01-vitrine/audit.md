# Rapport d'audit AuditAI : audit-01-vitrine

- **Dépôt audité** : audit-01-vitrine
- **Commit audité** : a56095fa67224949543b76de28c0deceb7744206
- **Date du rapport** : 2026-12-04T14:17:27+00:00
- **Modèle** : qwen3.5:4b, non sollicité pendant cet audit (option --llm absente) (local, via Ollama)
- **Outils** : beautifulsoup4, python

Ce rapport est généré par le reporter Python à partir des seuls résultats validés : le modèle ne rédige aucune partie du rapport.

## Synthèse

**44 problème(s) confirmé(s)** et **7 suspecté(s)**. Chaque case donne : confirmés + suspectés.

| Sévérité | Sécurité | Accessibilité | Green IT | Total |
|---|---:|---:|---:|---:|
| Critique | 3 + 0 | 0 + 0 | 0 + 0 | 3 + 0 |
| Majeure | 0 + 0 | 12 + 0 | 4 + 0 | 16 + 0 |
| Mineure | 0 + 0 | 10 + 7 | 15 + 0 | 25 + 7 |

## Couverture par axe

| Axe | Statut | Fichiers analysés | Confirmés | Suspectés | Erreurs |
|---|---|---:|---:|---:|---:|
| Sécurité | analysé | 12 | 3 | 0 | 0 |
| Accessibilité | analysé | 6 | 22 | 7 | 0 |
| Green IT | analysé | 21 | 19 | 0 | 0 |

## Problèmes confirmés (44)

### SEC-01. Secret écrit en clair dans le dépôt

- **Axe** : Sécurité · **Sévérité** : Critique · **Confiance** : haute
- **Emplacement** : contact.html, ligne 33
- **Détecté par** : python
- **Description** : Jeton au format reconnaissable (fournisseur connu) écrit en clair.
- **Impact** : Toute personne ayant accès au dépôt (ou à son historique git) peut réutiliser ce secret pour accéder au service ou à la base de données concernés.
- **Référence** : [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **Correction recommandée** : Retirer la valeur du code, la révoquer puis la régénérer (elle reste dans l'historique git), et la lire depuis une variable d'environnement ou un gestionnaire de secrets.

Preuve (secrets masqués) :

```html
src="https://www.google.com/maps/embed/v1/place?key=AIza****&q=Montreuil"
```

### SEC-02. Secret écrit en clair dans le dépôt

- **Axe** : Sécurité · **Sévérité** : Critique · **Confiance** : haute
- **Emplacement** : js/config.js, ligne 4
- **Détecté par** : python
- **Description** : Jeton au format reconnaissable (fournisseur connu) écrit en clair.
- **Impact** : Toute personne ayant accès au dépôt (ou à son historique git) peut réutiliser ce secret pour accéder au service ou à la base de données concernés.
- **Référence** : [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **Correction recommandée** : Retirer la valeur du code, la révoquer puis la régénérer (elle reste dans l'historique git), et la lire depuis une variable d'environnement ou un gestionnaire de secrets.

Preuve (secrets masqués) :

```js
googleMapsKey: "AIza****",
```

### SEC-03. Secret écrit en clair dans le dépôt

- **Axe** : Sécurité · **Sévérité** : Critique · **Confiance** : moyenne
- **Emplacement** : js/config.js, ligne 5
- **Détecté par** : python
- **Description** : Valeur littérale affectée à « brevoApiKey », nom désignant un secret.
- **Impact** : Toute personne ayant accès au dépôt (ou à son historique git) peut réutiliser ce secret pour accéder au service ou à la base de données concernés.
- **Référence** : [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **Correction recommandée** : Retirer la valeur du code, la révoquer puis la régénérer (elle reste dans l'historique git), et la lire depuis une variable d'environnement ou un gestionnaire de secrets.

Preuve (secrets masqués) :

```js
brevoApiKey: "xkey****",
```

### A11Y-01. Composant sans nom accessible ou sans rôle

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : contact.html, ligne 32
- **Détecté par** : python
- **Description** : L'iframe n'a pas d'attribut title.
- **Impact** : Une personne utilisant un lecteur d'écran ne sait pas ce que contient le cadre.
- **Référence** : [WCAG 2.2 - 4.1.2 Nom, rôle et valeur (RGAA 7.1, 11.9)](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html)
- **Correction recommandée** : Donner un texte visible ou un aria-label au bouton, un title à l'iframe, et un role et des états ARIA aux composants personnalisés (ou utiliser l'élément HTML natif).

Preuve (secrets masqués) :

```html
<iframe class="carte"
```

### A11Y-02. Image sans alternative textuelle

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : galerie.html, ligne 28
- **Détecté par** : python
- **Description** : La balise &lt;img&gt; n'a pas d'attribut alt : un lecteur d'écran ne peut pas restituer son contenu.
- **Impact** : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Correction recommandée** : Ajouter un alt qui décrit l'information portée par l'image, ou alt="" si elle est purement décorative.

Preuve (secrets masqués) :

```html
<img src="img/galerie-1.png">
```

### A11Y-03. Image sans alternative textuelle

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : galerie.html, ligne 29
- **Détecté par** : python
- **Description** : La balise &lt;img&gt; n'a pas d'attribut alt : un lecteur d'écran ne peut pas restituer son contenu.
- **Impact** : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Correction recommandée** : Ajouter un alt qui décrit l'information portée par l'image, ou alt="" si elle est purement décorative.

Preuve (secrets masqués) :

```html
<img src="img/galerie-2.png">
```

### A11Y-04. Image sans alternative textuelle

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : galerie.html, ligne 30
- **Détecté par** : python
- **Description** : La balise &lt;img&gt; n'a pas d'attribut alt : un lecteur d'écran ne peut pas restituer son contenu.
- **Impact** : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Correction recommandée** : Ajouter un alt qui décrit l'information portée par l'image, ou alt="" si elle est purement décorative.

Preuve (secrets masqués) :

```html
<img src="img/galerie-3.png">
```

### A11Y-05. Image sans alternative textuelle

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : galerie.html, ligne 31
- **Détecté par** : python
- **Description** : La balise &lt;img&gt; n'a pas d'attribut alt : un lecteur d'écran ne peut pas restituer son contenu.
- **Impact** : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Correction recommandée** : Ajouter un alt qui décrit l'information portée par l'image, ou alt="" si elle est purement décorative.

Preuve (secrets masqués) :

```html
<img src="img/galerie-4.png">
```

### A11Y-06. Image sans alternative textuelle

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : index.html, ligne 18
- **Détecté par** : python
- **Description** : La balise &lt;img&gt; n'a pas d'attribut alt : un lecteur d'écran ne peut pas restituer son contenu.
- **Impact** : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Correction recommandée** : Ajouter un alt qui décrit l'information portée par l'image, ou alt="" si elle est purement décorative.

Preuve (secrets masqués) :

```html
<a href="index.html"><img src="img/logo.png" class="logo"></a>
```

### A11Y-07. Composant sans nom accessible ou sans rôle

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : index.html, ligne 19
- **Détecté par** : python
- **Description** : Nom accessible non explicite : le seul texte de &lt;div&gt; est « ☰ », sans aria-label.
- **Impact** : Un lecteur d'écran annonce le nom du symbole (ou rien), sans dire à quoi sert l'élément.
- **Référence** : [WCAG 2.2 - 4.1.2 Nom, rôle et valeur (RGAA 7.1, 11.9)](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html)
- **Correction recommandée** : Donner un texte visible ou un aria-label au bouton, un title à l'iframe, et un role et des états ARIA aux composants personnalisés (ou utiliser l'élément HTML natif).

Preuve (secrets masqués) :

```html
<div class="burger" onclick="basculerMenu()">☰</div>
```

### A11Y-08. Fonctionnalité non utilisable au clavier

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : index.html, ligne 19
- **Détecté par** : python
- **Description** : L'élément &lt;div&gt; réagit au clic (onclick) mais ne peut pas recevoir le focus clavier (pas de tabindex).
- **Impact** : La fonctionnalité est inaccessible aux personnes qui naviguent au clavier.
- **Référence** : [WCAG 2.2 - 2.1.1 Clavier (RGAA 7.3)](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html)
- **Correction recommandée** : Utiliser un &lt;button&gt; ou un &lt;a href&gt; natif ; à défaut, ajouter role, tabindex="0" et la gestion des touches Entrée et Espace.

Preuve (secrets masqués) :

```html
<div class="burger" onclick="basculerMenu()">☰</div>
```

### A11Y-09. Composant sans nom accessible ou sans rôle

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : index.html, ligne 50
- **Détecté par** : python
- **Description** : Nom accessible non explicite : le seul texte de &lt;div&gt; est « ‹ », sans aria-label.
- **Impact** : Un lecteur d'écran annonce le nom du symbole (ou rien), sans dire à quoi sert l'élément.
- **Référence** : [WCAG 2.2 - 4.1.2 Nom, rôle et valeur (RGAA 7.1, 11.9)](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html)
- **Correction recommandée** : Donner un texte visible ou un aria-label au bouton, un title à l'iframe, et un role et des états ARIA aux composants personnalisés (ou utiliser l'élément HTML natif).

Preuve (secrets masqués) :

```html
<div class="fleche gauche" onclick="carrouselPrecedent()">‹</div>
```

### A11Y-10. Fonctionnalité non utilisable au clavier

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : index.html, ligne 50
- **Détecté par** : python
- **Description** : L'élément &lt;div&gt; réagit au clic (onclick) mais ne peut pas recevoir le focus clavier (pas de tabindex).
- **Impact** : La fonctionnalité est inaccessible aux personnes qui naviguent au clavier.
- **Référence** : [WCAG 2.2 - 2.1.1 Clavier (RGAA 7.3)](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html)
- **Correction recommandée** : Utiliser un &lt;button&gt; ou un &lt;a href&gt; natif ; à défaut, ajouter role, tabindex="0" et la gestion des touches Entrée et Espace.

Preuve (secrets masqués) :

```html
<div class="fleche gauche" onclick="carrouselPrecedent()">‹</div>
```

### A11Y-11. Composant sans nom accessible ou sans rôle

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : index.html, ligne 52
- **Détecté par** : python
- **Description** : Nom accessible non explicite : le seul texte de &lt;div&gt; est « › », sans aria-label.
- **Impact** : Un lecteur d'écran annonce le nom du symbole (ou rien), sans dire à quoi sert l'élément.
- **Référence** : [WCAG 2.2 - 4.1.2 Nom, rôle et valeur (RGAA 7.1, 11.9)](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html)
- **Correction recommandée** : Donner un texte visible ou un aria-label au bouton, un title à l'iframe, et un role et des états ARIA aux composants personnalisés (ou utiliser l'élément HTML natif).

Preuve (secrets masqués) :

```html
<div class="fleche droite" onclick="carrouselSuivant()">›</div>
```

### A11Y-12. Fonctionnalité non utilisable au clavier

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : index.html, ligne 52
- **Détecté par** : python
- **Description** : L'élément &lt;div&gt; réagit au clic (onclick) mais ne peut pas recevoir le focus clavier (pas de tabindex).
- **Impact** : La fonctionnalité est inaccessible aux personnes qui naviguent au clavier.
- **Référence** : [WCAG 2.2 - 2.1.1 Clavier (RGAA 7.3)](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html)
- **Correction recommandée** : Utiliser un &lt;button&gt; ou un &lt;a href&gt; natif ; à défaut, ajouter role, tabindex="0" et la gestion des touches Entrée et Espace.

Preuve (secrets masqués) :

```html
<div class="fleche droite" onclick="carrouselSuivant()">›</div>
```

### GREEN-01. Image trop lourde

- **Axe** : Green IT · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : img/galerie-1.png (fichier entier)
- **Détecté par** : python
- **Description** : Image de 2.1 Mo (2207249 octets), au-delà du seuil de 500 Ko.
- **Impact** : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Redimensionner l'image à sa taille d'affichage, la compresser et la servir en WebP ou AVIF, avec loading="lazy" hors écran.

Preuve (secrets masqués) :

```
Taille mesurée : 2.1 Mo (2207249 octets), 1200 x 900 px
```

### GREEN-02. Image trop lourde

- **Axe** : Green IT · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : img/galerie-2.png (fichier entier)
- **Détecté par** : python
- **Description** : Image de 2.8 Mo (2914882 octets), au-delà du seuil de 500 Ko.
- **Impact** : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Redimensionner l'image à sa taille d'affichage, la compresser et la servir en WebP ou AVIF, avec loading="lazy" hors écran.

Preuve (secrets masqués) :

```
Taille mesurée : 2.8 Mo (2914882 octets), 1200 x 900 px
```

### GREEN-03. Image trop lourde

- **Axe** : Green IT · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : img/galerie-3.png (fichier entier)
- **Détecté par** : python
- **Description** : Image de 2.8 Mo (2913345 octets), au-delà du seuil de 500 Ko.
- **Impact** : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Redimensionner l'image à sa taille d'affichage, la compresser et la servir en WebP ou AVIF, avec loading="lazy" hors écran.

Preuve (secrets masqués) :

```
Taille mesurée : 2.8 Mo (2913345 octets), 1200 x 900 px
```

### GREEN-04. Image trop lourde

- **Axe** : Green IT · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : img/galerie-4.png (fichier entier)
- **Détecté par** : python
- **Description** : Image de 2.4 Mo (2544253 octets), au-delà du seuil de 500 Ko.
- **Impact** : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Redimensionner l'image à sa taille d'affichage, la compresser et la servir en WebP ou AVIF, avec loading="lazy" hors écran.

Preuve (secrets masqués) :

```
Taille mesurée : 2.4 Mo (2544253 octets), 1200 x 900 px
```

### A11Y-13. Langue de la page absente

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : index.html, ligne 2
- **Détecté par** : python
- **Description** : La balise &lt;html&gt; n'indique pas la langue de la page (attribut lang absent ou vide).
- **Impact** : Les synthèses vocales risquent de lire le contenu avec une mauvaise prononciation.
- **Référence** : [WCAG 2.2 - 3.1.1 Langue de la page (RGAA 8.3, 8.4)](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
- **Correction recommandée** : Ajouter la langue principale du contenu sur la balise html, par exemple &lt;html lang="fr"&gt;.

Preuve (secrets masqués) :

```html
<html>
```

### A11Y-14. Lien sans texte explicite

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : index.html, ligne 18
- **Détecté par** : python
- **Description** : Le lien n'a aucun intitulé (ni texte, ni aria-label, ni image avec alt).
- **Impact** : Un lecteur d'écran annonce seulement « lien », sans indiquer sa destination.
- **Référence** : [WCAG 2.2 - 2.4.4 Fonction du lien (selon le contexte) (RGAA 6.1, 6.2)](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html)
- **Correction recommandée** : Donner à chaque lien un intitulé qui décrit sa destination, ou compléter un texte court avec aria-label.

Preuve (secrets masqués) :

```html
<a href="index.html"><img src="img/logo.png" class="logo"></a>
```

### A11Y-15. Structure non restituée : saut de niveau de titre ou étiquette non associée

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : index.html, ligne 57
- **Détecté par** : python
- **Description** : Saut de niveau de titre : &lt;h1&gt; (ligne 40) suivi de &lt;h3&gt;.
- **Impact** : La navigation par titres d'un lecteur d'écran donne une structure incohérente.
- **Référence** : [WCAG 2.2 - 1.3.1 Information et relations (RGAA 9.1, 11.1)](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html)
- **Correction recommandée** : Respecter une hiérarchie de titres sans saut ; associer chaque étiquette à son champ avec for/id ou en englobant le champ dans &lt;label&gt;.

Preuve (secrets masqués) :

```html
<h3>Prochains matchs</h3>
```

### A11Y-16. Structure non restituée : saut de niveau de titre ou étiquette non associée

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : index.html, ligne 74
- **Détecté par** : python
- **Description** : Saut de niveau de titre : &lt;h3&gt; (ligne 71) suivi de &lt;h5&gt;.
- **Impact** : La navigation par titres d'un lecteur d'écran donne une structure incohérente.
- **Référence** : [WCAG 2.2 - 1.3.1 Information et relations (RGAA 9.1, 11.1)](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html)
- **Correction recommandée** : Respecter une hiérarchie de titres sans saut ; associer chaque étiquette à son champ avec for/id ou en englobant le champ dans &lt;label&gt;.

Preuve (secrets masqués) :

```html
<h5>Basket</h5>
```

### A11Y-17. Champ de formulaire sans étiquette ni instruction

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : inscription.html, ligne 33
- **Détecté par** : python
- **Description** : Le champ &lt;input&gt; n'est décrit que par son placeholder.
- **Impact** : Le placeholder disparaît pendant la saisie et n'est pas toujours restitué comme une étiquette.
- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Correction recommandée** : Ajouter un &lt;label&gt; visible associé au champ ; garder le placeholder seulement comme exemple de saisie.

Preuve (secrets masqués) :

```html
<input type="text" name="nom" placeholder="Nom" class="obligatoire">
```

### A11Y-18. Champ de formulaire sans étiquette ni instruction

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : inscription.html, ligne 34
- **Détecté par** : python
- **Description** : Le champ &lt;input&gt; n'est décrit que par son placeholder.
- **Impact** : Le placeholder disparaît pendant la saisie et n'est pas toujours restitué comme une étiquette.
- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Correction recommandée** : Ajouter un &lt;label&gt; visible associé au champ ; garder le placeholder seulement comme exemple de saisie.

Preuve (secrets masqués) :

```html
<input type="text" name="prenom" placeholder="Prénom" class="obligatoire">
```

### A11Y-19. Champ de formulaire sans étiquette ni instruction

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : inscription.html, ligne 35
- **Détecté par** : python
- **Description** : Le champ &lt;input&gt; n'est décrit que par son placeholder.
- **Impact** : Le placeholder disparaît pendant la saisie et n'est pas toujours restitué comme une étiquette.
- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Correction recommandée** : Ajouter un &lt;label&gt; visible associé au champ ; garder le placeholder seulement comme exemple de saisie.

Preuve (secrets masqués) :

```html
<input type="text" name="naissance" placeholder="Date de naissance (JJ/MM/AAAA)" class="obligatoire">
```

### A11Y-20. Champ de formulaire sans étiquette ni instruction

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : inscription.html, ligne 47
- **Détecté par** : python
- **Description** : Le champ &lt;input&gt; n'est décrit que par son placeholder.
- **Impact** : Le placeholder disparaît pendant la saisie et n'est pas toujours restitué comme une étiquette.
- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Correction recommandée** : Ajouter un &lt;label&gt; visible associé au champ ; garder le placeholder seulement comme exemple de saisie.

Preuve (secrets masqués) :

```html
<input type="email" name="email" placeholder="E-mail" class="obligatoire">
```

### A11Y-21. Champ de formulaire sans étiquette ni instruction

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : inscription.html, ligne 48
- **Détecté par** : python
- **Description** : Le champ &lt;input&gt; n'est décrit que par son placeholder.
- **Impact** : Le placeholder disparaît pendant la saisie et n'est pas toujours restitué comme une étiquette.
- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Correction recommandée** : Ajouter un &lt;label&gt; visible associé au champ ; garder le placeholder seulement comme exemple de saisie.

Preuve (secrets masqués) :

```html
<input type="tel" name="telephone" placeholder="Téléphone">
```

### A11Y-22. Champ de formulaire sans étiquette ni instruction

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : inscription.html, ligne 49
- **Détecté par** : python
- **Description** : Le champ &lt;input&gt; n'est décrit que par son placeholder.
- **Impact** : Le placeholder disparaît pendant la saisie et n'est pas toujours restitué comme une étiquette.
- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Correction recommandée** : Ajouter un &lt;label&gt; visible associé au champ ; garder le placeholder seulement comme exemple de saisie.

Preuve (secrets masqués) :

```html
<input type="text" name="adresse" placeholder="Adresse postale">
```

### GREEN-05. Police externe chargée par la page

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : contact.html, ligne 7
- **Détecté par** : python
- **Description** : Police chargée depuis un domaine externe : https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&amp;family=Open+Sans:wght@300..800&amp;family=Bebas+Neue&amp;family=Pacifico&amp;display=swap
- **Impact** : Requêtes supplémentaires vers un tiers à chaque visite, poids des fichiers de police et affichage retardé du texte.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Privilégier les polices système, sinon auto-héberger une seule police en WOFF2, réduite aux caractères et graisses utilisés.

Preuve (secrets masqués) :

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&display=swap">
```

### GREEN-06. Police externe chargée par la page

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : galerie.html, ligne 7
- **Détecté par** : python
- **Description** : Police chargée depuis un domaine externe : https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&amp;family=Open+Sans:wght@300..800&amp;family=Bebas+Neue&amp;family=Pacifico&amp;display=swap
- **Impact** : Requêtes supplémentaires vers un tiers à chaque visite, poids des fichiers de police et affichage retardé du texte.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Privilégier les polices système, sinon auto-héberger une seule police en WOFF2, réduite aux caractères et graisses utilisés.

Preuve (secrets masqués) :

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&display=swap">
```

### GREEN-07. Image trop lourde

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : img/logo.png (fichier entier)
- **Détecté par** : python
- **Description** : Image de 858 Ko (878462 octets), au-delà du seuil de 500 Ko.
- **Impact** : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Redimensionner l'image à sa taille d'affichage, la compresser et la servir en WebP ou AVIF, avec loading="lazy" hors écran.

Preuve (secrets masqués) :

```
Taille mesurée : 858 Ko (878462 octets), 800 x 800 px
```

### GREEN-08. Police externe chargée par la page

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : index.html, ligne 7
- **Détecté par** : python
- **Description** : Police chargée depuis un domaine externe : https://fonts.googleapis.com
- **Impact** : Requêtes supplémentaires vers un tiers à chaque visite, poids des fichiers de police et affichage retardé du texte.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Privilégier les polices système, sinon auto-héberger une seule police en WOFF2, réduite aux caractères et graisses utilisés.

Preuve (secrets masqués) :

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
```

### GREEN-09. Police externe chargée par la page

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : index.html, ligne 8
- **Détecté par** : python
- **Description** : Police chargée depuis un domaine externe : https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&amp;family=Open+Sans:wght@300..800&amp;family=Bebas+Neue&amp;family=Pacifico&amp;display=swap
- **Impact** : Requêtes supplémentaires vers un tiers à chaque visite, poids des fichiers de police et affichage retardé du texte.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Privilégier les polices système, sinon auto-héberger une seule police en WOFF2, réduite aux caractères et graisses utilisés.

Preuve (secrets masqués) :

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&display=swap">
```

### GREEN-10. Script externe chargé par la page

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : index.html, ligne 11
- **Détecté par** : python
- **Description** : Script chargé depuis un domaine externe : https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js
- **Impact** : Requête et exécution d'un script tiers à chaque visite : poids transféré, temps CPU et dépendance à un domaine externe.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Supprimer les scripts tiers non indispensables ; sinon les héberger localement, minifiés, chargés avec defer.

Preuve (secrets masqués) :

```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js"></script>
```

### GREEN-11. Script externe chargé par la page

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : index.html, ligne 12
- **Détecté par** : python
- **Description** : Script chargé depuis un domaine externe : https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/js/bootstrap.js
- **Impact** : Requête et exécution d'un script tiers à chaque visite : poids transféré, temps CPU et dépendance à un domaine externe.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Supprimer les scripts tiers non indispensables ; sinon les héberger localement, minifiés, chargés avec defer.

Preuve (secrets masqués) :

```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/js/bootstrap.js"></script>
```

### GREEN-12. Script externe chargé par la page

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : index.html, ligne 13
- **Détecté par** : python
- **Description** : Script chargé depuis un domaine externe : https://cdnjs.cloudflare.com/ajax/libs/lodash.js/4.17.15/lodash.js
- **Impact** : Requête et exécution d'un script tiers à chaque visite : poids transféré, temps CPU et dépendance à un domaine externe.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Supprimer les scripts tiers non indispensables ; sinon les héberger localement, minifiés, chargés avec defer.

Preuve (secrets masqués) :

```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/lodash.js/4.17.15/lodash.js"></script>
```

### GREEN-13. Script externe chargé par la page

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : index.html, ligne 14
- **Détecté par** : python
- **Description** : Script chargé depuis un domaine externe : https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js
- **Impact** : Requête et exécution d'un script tiers à chaque visite : poids transféré, temps CPU et dépendance à un domaine externe.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Supprimer les scripts tiers non indispensables ; sinon les héberger localement, minifiés, chargés avec defer.

Preuve (secrets masqués) :

```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js"></script>
```

### GREEN-14. Police externe chargée par la page

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : inscription.html, ligne 7
- **Détecté par** : python
- **Description** : Police chargée depuis un domaine externe : https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&amp;family=Open+Sans:wght@300..800&amp;family=Bebas+Neue&amp;family=Pacifico&amp;display=swap
- **Impact** : Requêtes supplémentaires vers un tiers à chaque visite, poids des fichiers de police et affichage retardé du texte.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Privilégier les polices système, sinon auto-héberger une seule police en WOFF2, réduite aux caractères et graisses utilisés.

Preuve (secrets masqués) :

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&display=swap">
```

### GREEN-15. Script externe chargé par la page

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : inscription.html, ligne 10
- **Détecté par** : python
- **Description** : Script chargé depuis un domaine externe : https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js
- **Impact** : Requête et exécution d'un script tiers à chaque visite : poids transféré, temps CPU et dépendance à un domaine externe.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Supprimer les scripts tiers non indispensables ; sinon les héberger localement, minifiés, chargés avec defer.

Preuve (secrets masqués) :

```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js"></script>
```

### GREEN-16. Script externe chargé par la page

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : inscription.html, ligne 11
- **Détecté par** : python
- **Description** : Script chargé depuis un domaine externe : https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js
- **Impact** : Requête et exécution d'un script tiers à chaque visite : poids transféré, temps CPU et dépendance à un domaine externe.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Supprimer les scripts tiers non indispensables ; sinon les héberger localement, minifiés, chargés avec defer.

Preuve (secrets masqués) :

```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js"></script>
```

### GREEN-17. Dépendance lourde connue

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : package.json, ligne 10
- **Détecté par** : python
- **Description** : Dépendance jquery (remplaçable par les API DOM natives), déclarée en version 3.4.1.
- **Impact** : Le code de la dépendance alourdit le bundle livré à chaque utilisateur alors que des alternatives natives ou plus légères existent.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Remplacer moment par Intl, date-fns ou Day.js ; lodash par des fonctions natives ou des imports unitaires (lodash-es) ; jquery par les API DOM natives.

Preuve (secrets masqués) :

```json
"jquery": "3.4.1",
```

### GREEN-18. Dépendance lourde connue

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : package.json, ligne 11
- **Détecté par** : python
- **Description** : Dépendance lodash complet (importé en bloc au lieu de fonctions unitaires), déclarée en version 4.17.15.
- **Impact** : Le code de la dépendance alourdit le bundle livré à chaque utilisateur alors que des alternatives natives ou plus légères existent.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Remplacer moment par Intl, date-fns ou Day.js ; lodash par des fonctions natives ou des imports unitaires (lodash-es) ; jquery par les API DOM natives.

Preuve (secrets masqués) :

```json
"lodash": "4.17.15",
```

### GREEN-19. Dépendance lourde connue

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : package.json, ligne 12
- **Détecté par** : python
- **Description** : Dépendance moment (bibliothèque de dates volumineuse, non modulaire), déclarée en version 2.29.1.
- **Impact** : Le code de la dépendance alourdit le bundle livré à chaque utilisateur alors que des alternatives natives ou plus légères existent.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Remplacer moment par Intl, date-fns ou Day.js ; lodash par des fonctions natives ou des imports unitaires (lodash-es) ; jquery par les API DOM natives.

Preuve (secrets masqués) :

```json
"moment": "2.29.1"
```

## Problèmes suspectés (7)

### A11Y-23. Lien sans texte explicite

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : moyenne
- **Emplacement** : index.html, ligne 76
- **Détecté par** : python
- **Description** : Le texte du lien ("En savoir plus") ne décrit pas sa destination hors contexte.
- **Impact** : Dans la liste des liens d'un lecteur d'écran, ce lien est incompréhensible.
- **Référence** : [WCAG 2.2 - 2.4.4 Fonction du lien (selon le contexte) (RGAA 6.1, 6.2)](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html)
- **Correction recommandée** : Donner à chaque lien un intitulé qui décrit sa destination, ou compléter un texte court avec aria-label.

Preuve (secrets masqués) :

```html
<a href="contact.html">En savoir plus</a>
```

### A11Y-24. Lien sans texte explicite

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : moyenne
- **Emplacement** : index.html, ligne 81
- **Détecté par** : python
- **Description** : Le texte du lien ("En savoir plus") ne décrit pas sa destination hors contexte.
- **Impact** : Dans la liste des liens d'un lecteur d'écran, ce lien est incompréhensible.
- **Référence** : [WCAG 2.2 - 2.4.4 Fonction du lien (selon le contexte) (RGAA 6.1, 6.2)](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html)
- **Correction recommandée** : Donner à chaque lien un intitulé qui décrit sa destination, ou compléter un texte court avec aria-label.

Preuve (secrets masqués) :

```html
<a href="contact.html">En savoir plus</a>
```

### A11Y-25. Lien sans texte explicite

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : moyenne
- **Emplacement** : index.html, ligne 86
- **Détecté par** : python
- **Description** : Le texte du lien ("En savoir plus") ne décrit pas sa destination hors contexte.
- **Impact** : Dans la liste des liens d'un lecteur d'écran, ce lien est incompréhensible.
- **Référence** : [WCAG 2.2 - 2.4.4 Fonction du lien (selon le contexte) (RGAA 6.1, 6.2)](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html)
- **Correction recommandée** : Donner à chaque lien un intitulé qui décrit sa destination, ou compléter un texte court avec aria-label.

Preuve (secrets masqués) :

```html
<a href="contact.html">En savoir plus</a>
```

### A11Y-26. Champ de formulaire sans étiquette ni instruction

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : moyenne
- **Emplacement** : inscription.html, ligne 33
- **Détecté par** : python
- **Description** : Le champ &lt;input&gt; est marqué obligatoire (class="obligatoire") mais n'a ni attribut required ni aria-required="true".
- **Impact** : Le caractère obligatoire n'est pas restitué par les technologies d'assistance : l'erreur n'est découverte qu'à l'envoi du formulaire.
- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Correction recommandée** : Ajouter un &lt;label&gt; visible associé au champ ; garder le placeholder seulement comme exemple de saisie.

Preuve (secrets masqués) :

```html
<input type="text" name="nom" placeholder="Nom" class="obligatoire">
```

### A11Y-27. Champ de formulaire sans étiquette ni instruction

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : moyenne
- **Emplacement** : inscription.html, ligne 34
- **Détecté par** : python
- **Description** : Le champ &lt;input&gt; est marqué obligatoire (class="obligatoire") mais n'a ni attribut required ni aria-required="true".
- **Impact** : Le caractère obligatoire n'est pas restitué par les technologies d'assistance : l'erreur n'est découverte qu'à l'envoi du formulaire.
- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Correction recommandée** : Ajouter un &lt;label&gt; visible associé au champ ; garder le placeholder seulement comme exemple de saisie.

Preuve (secrets masqués) :

```html
<input type="text" name="prenom" placeholder="Prénom" class="obligatoire">
```

### A11Y-28. Champ de formulaire sans étiquette ni instruction

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : moyenne
- **Emplacement** : inscription.html, ligne 35
- **Détecté par** : python
- **Description** : Le champ &lt;input&gt; est marqué obligatoire (class="obligatoire") mais n'a ni attribut required ni aria-required="true".
- **Impact** : Le caractère obligatoire n'est pas restitué par les technologies d'assistance : l'erreur n'est découverte qu'à l'envoi du formulaire.
- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Correction recommandée** : Ajouter un &lt;label&gt; visible associé au champ ; garder le placeholder seulement comme exemple de saisie.

Preuve (secrets masqués) :

```html
<input type="text" name="naissance" placeholder="Date de naissance (JJ/MM/AAAA)" class="obligatoire">
```

### A11Y-29. Champ de formulaire sans étiquette ni instruction

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : moyenne
- **Emplacement** : inscription.html, ligne 47
- **Détecté par** : python
- **Description** : Le champ &lt;input&gt; est marqué obligatoire (class="obligatoire") mais n'a ni attribut required ni aria-required="true".
- **Impact** : Le caractère obligatoire n'est pas restitué par les technologies d'assistance : l'erreur n'est découverte qu'à l'envoi du formulaire.
- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Correction recommandée** : Ajouter un &lt;label&gt; visible associé au champ ; garder le placeholder seulement comme exemple de saisie.

Preuve (secrets masqués) :

```html
<input type="email" name="email" placeholder="E-mail" class="obligatoire">
```

## Non-applicabilité

Les trois axes sont applicables à ce dépôt.

## Limites

### Sécurité

- Analyse statique par motifs (expressions régulières) : le flux de données n'est pas suivi d'un fichier à l'autre ; une variable non visible sur la ligne est signalée comme suspectée.
- Dépendances vulnérables (OSV), routes sans autorisation, CSRF et XSS ne sont pas couverts par cette version minimale de l'outil.

### Accessibilité

- Contraste (WCAG 1.4.3) mesuré seulement quand color et background-color sont écrits en dur dans la même règle CSS ; héritage et superposition réels non vérifiés. 11 règle(s) CSS avec une couleur de texte non mesurable statiquement (fond absent, variable, transparence) : à vérifier manuellement.
- Analyse statique du code source : le rendu réel dans le navigateur n'est pas vérifié.
- Focus visible, ordre de tabulation et gestionnaires JavaScript (addEventListener) ne sont pas vérifiés.

### Green IT

- Mesures statiques sur les fichiers du dépôt : le poids réellement transféré (compression, cache, chargement différé) n'est pas mesuré, aucune estimation CO2 n'est produite.
- Les ressources externes ajoutées dynamiquement en JavaScript ne sont pas détectées.

### Général

- Contrôle des preuves minimal : existence du fichier et des lignes citées ; l'extrait n'est pas recomparé au fichier par un validator complet.
- Les constats viennent d'outils déterministes Python ; seuls les constats d'accessibilité peuvent être soumis au modèle local (option --llm).

## Erreurs

Aucune erreur pendant l'audit.

## Contrôle des preuves

Aucun finding rejeté par le validator.

## Fichiers non analysés

8 fichier(s) non analysé(s). Liste complète dans coverage.json.

| Raison | Nombre | Exemples |
|---|---:|---|
| type « .gitattributes » couvert par aucun outil de contenu | 1 | .gitattributes |
| documentation, non analysée | 1 | README.md |
| image : poids mesuré par Green IT, contenu non analysé | 6 | img/galerie-1.png, img/galerie-2.png, img/galerie-3.png |
