# Rapport d'audit AuditAI : audit-00-echauffement

- **Dépôt audité** : audit-00-echauffement
- **Commit audité** : 21e195e820821ffeaf26a27a31693b718ba310be
- **Date du rapport** : 2026-12-04T14:17:26+00:00
- **Modèle** : qwen3.5:4b, non sollicité pendant cet audit (option --llm absente) (local, via Ollama)
- **Outils** : beautifulsoup4, python

Ce rapport est généré par le reporter Python à partir des seuls résultats validés : le modèle ne rédige aucune partie du rapport.

## Synthèse

**10 problème(s) confirmé(s)** et **0 suspecté(s)**. Chaque case donne : confirmés + suspectés.

| Sévérité | Sécurité | Accessibilité | Green IT | Total |
|---|---:|---:|---:|---:|
| Critique | 1 + 0 | 0 + 0 | 0 + 0 | 1 + 0 |
| Majeure | 0 + 0 | 2 + 0 | 1 + 0 | 3 + 0 |
| Mineure | 0 + 0 | 3 + 0 | 3 + 0 | 6 + 0 |

## Couverture par axe

| Axe | Statut | Fichiers analysés | Confirmés | Suspectés | Erreurs |
|---|---|---:|---:|---:|---:|
| Sécurité | analysé | 3 | 1 | 0 | 0 |
| Accessibilité | analysé | 2 | 5 | 0 | 0 |
| Green IT | analysé | 9 | 4 | 0 | 0 |

## Problèmes confirmés (10)

### SEC-01. Secret écrit en clair dans le dépôt

- **Axe** : Sécurité · **Sévérité** : Critique · **Confiance** : haute
- **Emplacement** : script.js, ligne 1
- **Détecté par** : python
- **Description** : Jeton au format reconnaissable (fournisseur connu) écrit en clair.
- **Impact** : Toute personne ayant accès au dépôt (ou à son historique git) peut réutiliser ce secret pour accéder au service ou à la base de données concernés.
- **Référence** : [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **Correction recommandée** : Retirer la valeur du code, la révoquer puis la régénérer (elle reste dans l'historique git), et la lire depuis une variable d'environnement ou un gestionnaire de secrets.

Preuve (secrets masqués) :

```js
const MAPS_API_KEY = "AIza****";
```

### A11Y-01. Image sans alternative textuelle

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : index.html, ligne 13
- **Détecté par** : python
- **Description** : La balise &lt;img&gt; n'a pas d'attribut alt : un lecteur d'écran ne peut pas restituer son contenu.
- **Impact** : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Correction recommandée** : Ajouter un alt qui décrit l'information portée par l'image, ou alt="" si elle est purement décorative.

Preuve (secrets masqués) :

```html
<img src="img/logo.png" class="logo">
```

### A11Y-02. Fonctionnalité non utilisable au clavier

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : index.html, ligne 40
- **Détecté par** : python
- **Description** : L'élément &lt;div&gt; réagit au clic (onclick) mais ne peut pas recevoir le focus clavier (pas de tabindex).
- **Impact** : La fonctionnalité est inaccessible aux personnes qui naviguent au clavier.
- **Référence** : [WCAG 2.2 - 2.1.1 Clavier (RGAA 7.3)](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html)
- **Correction recommandée** : Utiliser un &lt;button&gt; ou un &lt;a href&gt; natif ; à défaut, ajouter role, tabindex="0" et la gestion des touches Entrée et Espace.

Preuve (secrets masqués) :

```html
<div class="bouton" onclick="ouvrirCommande()">Commander</div>
```

### GREEN-01. Image trop lourde

- **Axe** : Green IT · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : img/devanture.png (fichier entier)
- **Détecté par** : python
- **Description** : Image de 3.8 Mo (4014138 octets), au-delà du seuil de 500 Ko.
- **Impact** : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Redimensionner l'image à sa taille d'affichage, la compresser et la servir en WebP ou AVIF, avec loading="lazy" hors écran.

Preuve (secrets masqués) :

```
Taille mesurée : 3.8 Mo (4014138 octets), 1600 x 1100 px
```

### A11Y-03. Langue de la page absente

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

### A11Y-04. Structure non restituée : saut de niveau de titre ou étiquette non associée

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : index.html, ligne 24
- **Détecté par** : python
- **Description** : Saut de niveau de titre : &lt;h1&gt; (ligne 14) suivi de &lt;h4&gt;.
- **Impact** : La navigation par titres d'un lecteur d'écran donne une structure incohérente.
- **Référence** : [WCAG 2.2 - 1.3.1 Information et relations (RGAA 9.1, 11.1)](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html)
- **Correction recommandée** : Respecter une hiérarchie de titres sans saut ; associer chaque étiquette à son champ avec for/id ou en englobant le champ dans &lt;label&gt;.

Preuve (secrets masqués) :

```html
<h4>Bienvenue</h4>
```

### A11Y-05. Champ de formulaire sans étiquette ni instruction

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : index.html, ligne 49
- **Détecté par** : python
- **Description** : Le champ &lt;input&gt; n'est décrit que par son placeholder.
- **Impact** : Le placeholder disparaît pendant la saisie et n'est pas toujours restitué comme une étiquette.
- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Correction recommandée** : Ajouter un &lt;label&gt; visible associé au champ ; garder le placeholder seulement comme exemple de saisie.

Preuve (secrets masqués) :

```html
<input type="email" name="email" placeholder="Votre e-mail">
```

### GREEN-02. Image trop lourde

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : img/logo.png (fichier entier)
- **Détecté par** : python
- **Description** : Image de 775 Ko (793827 octets), au-delà du seuil de 500 Ko.
- **Impact** : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Redimensionner l'image à sa taille d'affichage, la compresser et la servir en WebP ou AVIF, avec loading="lazy" hors écran.

Preuve (secrets masqués) :

```
Taille mesurée : 775 Ko (793827 octets), 600 x 600 px
```

### GREEN-03. Police externe chargée par la page

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : index.html, ligne 7
- **Détecté par** : python
- **Description** : Police chargée depuis un domaine externe : https://fonts.googleapis.com/css2?family=Playfair+Display:wght@100..900&amp;family=Lobster&amp;family=Roboto:wght@100;300;400;500;700;900&amp;display=swap
- **Impact** : Requêtes supplémentaires vers un tiers à chaque visite, poids des fichiers de police et affichage retardé du texte.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Privilégier les polices système, sinon auto-héberger une seule police en WOFF2, réduite aux caractères et graisses utilisés.

Preuve (secrets masqués) :

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@100..900&family=Lobster&family=Roboto:wght@100;300;400;500;700;900&display=swap">
```

### GREEN-04. Script externe chargé par la page

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : index.html, ligne 9
- **Détecté par** : python
- **Description** : Script chargé depuis un domaine externe : https://code.jquery.com/jquery-3.7.1.js
- **Impact** : Requête et exécution d'un script tiers à chaque visite : poids transféré, temps CPU et dépendance à un domaine externe.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Supprimer les scripts tiers non indispensables ; sinon les héberger localement, minifiés, chargés avec defer.

Preuve (secrets masqués) :

```html
<script src="https://code.jquery.com/jquery-3.7.1.js"></script>
```

## Problèmes suspectés (0)

Aucun problème suspecté.

## Non-applicabilité

Les trois axes sont applicables à ce dépôt.

## Limites

### Sécurité

- Analyse statique par motifs (expressions régulières) : le flux de données n'est pas suivi d'un fichier à l'autre ; une variable non visible sur la ligne est signalée comme suspectée.
- Dépendances vulnérables (OSV), routes sans autorisation, CSRF et XSS ne sont pas couverts par cette version minimale de l'outil.

### Accessibilité

- Contraste (WCAG 1.4.3) mesuré seulement quand color et background-color sont écrits en dur dans la même règle CSS ; héritage et superposition réels non vérifiés. 2 règle(s) CSS avec une couleur de texte non mesurable statiquement (fond absent, variable, transparence) : à vérifier manuellement.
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

5 fichier(s) non analysé(s). Liste complète dans coverage.json.

| Raison | Nombre | Exemples |
|---|---:|---|
| type « .gitattributes » couvert par aucun outil de contenu | 1 | .gitattributes |
| documentation, non analysée | 1 | README.md |
| image : poids mesuré par Green IT, contenu non analysé | 3 | img/devanture.png, img/logo.png, img/separateur.svg |
