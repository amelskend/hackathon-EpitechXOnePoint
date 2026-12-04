# Rapport d'audit AuditAI : audit-finale

- **Dépôt audité** : audit-finale
- **Commit audité** : b2d17d7e7a46486c75c47cd8ca1350858c561af0
- **Date du rapport** : 2026-12-04T14:10:59+00:00
- **Modèle** : qwen3.5:4b (local, via Ollama)
- **Outils** : beautifulsoup4, llm, ollama qwen3.5:4b, python

Ce rapport est généré par le reporter Python à partir des seuls résultats validés : le modèle ne rédige aucune partie du rapport.

## Synthèse

**17 problème(s) confirmé(s)** et **2 suspecté(s)**. Chaque case donne : confirmés + suspectés.

| Sévérité | Sécurité | Accessibilité | Green IT | Total |
|---|---:|---:|---:|---:|
| Critique | 2 + 0 | 0 + 0 | 0 + 0 | 2 + 0 |
| Majeure | 0 + 1 | 4 + 0 | 1 + 0 | 5 + 1 |
| Mineure | 0 + 0 | 4 + 1 | 6 + 0 | 10 + 1 |

## Couverture par axe

| Axe | Statut | Fichiers analysés | Confirmés | Suspectés | Erreurs |
|---|---|---:|---:|---:|---:|
| Sécurité | analysé | 11 | 2 | 1 | 0 |
| Accessibilité | analysé | 5 | 8 | 1 | 0 |
| Green IT | analysé | 20 | 7 | 0 | 0 |

## Problèmes confirmés (17)

### SEC-01. Fichier .env versionné contenant des secrets

- **Axe** : Sécurité · **Sévérité** : Critique · **Confiance** : haute
- **Emplacement** : .env, ligne 2
- **Détecté par** : python
- **Description** : Fichier .env listé par git ls-files, avec 1 valeur(s) sensible(s) : SESSION\_SECRET.
- **Impact** : Les secrets de configuration sont publiés avec le code et restent dans l'historique git.
- **Référence** : [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **Correction recommandée** : Retirer le fichier du suivi (git rm --cached), l'ajouter à .gitignore, fournir un .env.example sans valeurs et révoquer les secrets exposés.

Preuve (secrets masqués) :

```
SESSION_SECRET=covo****
```

### SEC-02. Exécution dynamique de code (eval, exec, new Function)

- **Axe** : Sécurité · **Sévérité** : Critique · **Confiance** : haute
- **Emplacement** : routes/trajets.js, ligne 23
- **Détecté par** : python
- **Description** : Appel à eval sur une valeur non littérale issue de l'entrée utilisateur.
- **Impact** : Si la chaîne évaluée contient une donnée externe, un attaquant peut exécuter du code arbitraire sur le serveur ou dans le navigateur.
- **Référence** : [CWE-95](https://cwe.mitre.org/data/definitions/95.html)
- **Correction recommandée** : Supprimer eval, exec et new Function ; utiliser JSON.parse, ast.literal\_eval ou une table de correspondance explicite des opérations autorisées.

Preuve (secrets masqués) :

```js
liste = lignes.filter(function (trajet) { return eval(req.query.filtre); });
```

### A11Y-01. Contraste du texte insuffisant

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : public/css/style.css, lignes 65–70
- **Détecté par** : python, llm
- **Description** : Règle « .bouton » : texte #fff sur fond #8bc34a, contraste calculé 2.10:1, inférieur au seuil de 4.5:1.
- **Impact** : Le texte est difficile à lire pour les personnes malvoyantes ou en plein soleil.
- **Référence** : [WCAG 2.2 - 1.4.3 Contraste minimum (RGAA 3.2)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- **Correction recommandée** : Choisir des couleurs de texte et de fond qui atteignent au moins 4.5:1 (3:1 pour un grand texte).

Preuve (secrets masqués) :

```css
.bouton {
  display: inline-block;
  padding: 0.6rem 1.2rem;
  background: #8bc34a;
  color: #fff;
  text-decoration: none;
```

Correction proposée :

```css
.bouton {
  display: inline-block;
  padding: 0.6rem 1.2rem;
  background: #8bc34a;
  color: #000;
  text-decoration: none;
}
```

### A11Y-02. Champ de formulaire sans étiquette ni instruction

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : views/index.ejs, ligne 10
- **Détecté par** : python, llm
- **Description** : Le champ &lt;select&gt; n'a ni &lt;label&gt;, ni aria-label, ni aria-labelledby, ni title.
- **Impact** : Une personne utilisant un lecteur d'écran ne sait pas quoi saisir dans ce champ.
- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Correction recommandée** : Ajouter un &lt;label&gt; visible associé au champ ; garder le placeholder seulement comme exemple de saisie.

Preuve (secrets masqués) :

```html
<select name="filtre">
```

Correction proposée :

```html
<select name="filtre" id="filtre">
      <option value="">Tous les trajets</option>
      <option value="trajet.prix <= 3">3 € ou moins</option>
      <option value="trajet.places >= 2">Au moins 2 places</option>
    </select>
    <label for="filtre">Filtre de recherche</label>
```

### A11Y-03. Image sans alternative textuelle

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : views/index.ejs, ligne 25
- **Détecté par** : python, llm
- **Description** : La balise &lt;img&gt; n'a pas d'attribut alt : un lecteur d'écran ne peut pas restituer son contenu.
- **Impact** : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Correction recommandée** : Ajouter un alt qui décrit l'information portée par l'image, ou alt="" si elle est purement décorative.

Preuve (secrets masqués) :

```html
<img src="/public/img/avatars/<%= t.avatar %>" class="avatar">
```

Correction proposée :

```html
<img src="/public/img/avatars/<%= t.avatar %>" class="avatar" alt="Photo de <%= t.prenom %>">
```

### A11Y-04. Composant sans nom accessible ou sans rôle

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : views/trajet.ejs, ligne 16
- **Détecté par** : python
- **Description** : L'iframe n'a pas d'attribut title.
- **Impact** : Une personne utilisant un lecteur d'écran ne sait pas ce que contient le cadre.
- **Référence** : [WCAG 2.2 - 4.1.2 Nom, rôle et valeur (RGAA 7.1, 11.9)](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html)
- **Correction recommandée** : Donner un texte visible ou un aria-label au bouton, un title à l'iframe, et un role et des états ARIA aux composants personnalisés (ou utiliser l'élément HTML natif).

Preuve (secrets masqués) :

```html
<iframe src="https://www.openstreetmap.org/export/embed.html?bbox=-1.66,48.10,-1.62,48.13" width="100%" height="300"></iframe>
```

### GREEN-01. Image trop lourde

- **Axe** : Green IT · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : public/img/campus.png (fichier entier)
- **Détecté par** : python
- **Description** : Image de 3.3 Mo (3408485 octets), au-delà du seuil de 500 Ko.
- **Impact** : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Redimensionner l'image à sa taille d'affichage, la compresser et la servir en WebP ou AVIF, avec loading="lazy" hors écran.

Preuve (secrets masqués) :

```
Taille mesurée : 3.3 Mo (3408485 octets), 1700 x 900 px
```

### A11Y-05. Champ de formulaire sans étiquette ni instruction

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : views/index.ejs, ligne 9
- **Détecté par** : python, llm
- **Description** : Le champ &lt;input&gt; n'est décrit que par son placeholder.
- **Impact** : Le placeholder disparaît pendant la saisie et n'est pas toujours restitué comme une étiquette.
- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Correction recommandée** : Ajouter un &lt;label&gt; visible associé au champ ; garder le placeholder seulement comme exemple de saisie.

Preuve (secrets masqués) :

```html
<input type="text" name="ville" value="<%= ville %>" placeholder="Ville de départ">
```

Correction proposée :

```html
<label for="ville">Ville de départ</label><input type="text" name="ville" id="ville" value="<%= ville %>" placeholder="Ville de départ">
```

### A11Y-06. Langue de la page absente

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : views/partials/entete.ejs, ligne 2
- **Détecté par** : python
- **Description** : La balise &lt;html&gt; n'indique pas la langue de la page (attribut lang absent ou vide).
- **Impact** : Les synthèses vocales risquent de lire le contenu avec une mauvaise prononciation.
- **Référence** : [WCAG 2.2 - 3.1.1 Langue de la page (RGAA 8.3, 8.4)](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
- **Correction recommandée** : Ajouter la langue principale du contenu sur la balise html, par exemple &lt;html lang="fr"&gt;.

Preuve (secrets masqués) :

```html
<html>
```

### A11Y-07. Lien sans texte explicite

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : views/partials/entete.ejs, ligne 16
- **Détecté par** : python
- **Description** : Le lien n'a aucun intitulé (ni texte, ni aria-label, ni image avec alt).
- **Impact** : Un lecteur d'écran annonce seulement « lien », sans indiquer sa destination.
- **Référence** : [WCAG 2.2 - 2.4.4 Fonction du lien (selon le contexte) (RGAA 6.1, 6.2)](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html)
- **Correction recommandée** : Donner à chaque lien un intitulé qui décrit sa destination, ou compléter un texte court avec aria-label.

Preuve (secrets masqués) :

```html
<a href="/"><i class="fa-solid fa-car"></i></a>
```

### A11Y-08. Lien sans texte explicite

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : views/partials/entete.ejs, ligne 17
- **Détecté par** : python
- **Description** : Le lien n'a aucun intitulé (ni texte, ni aria-label, ni image avec alt).
- **Impact** : Un lecteur d'écran annonce seulement « lien », sans indiquer sa destination.
- **Référence** : [WCAG 2.2 - 2.4.4 Fonction du lien (selon le contexte) (RGAA 6.1, 6.2)](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html)
- **Correction recommandée** : Donner à chaque lien un intitulé qui décrit sa destination, ou compléter un texte court avec aria-label.

Preuve (secrets masqués) :

```html
<a href="/compte"><i class="fa-solid fa-user"></i></a>
```

### GREEN-02. Dépendance lourde connue

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : package.json, ligne 15
- **Détecté par** : python
- **Description** : Dépendance moment (bibliothèque de dates volumineuse, non modulaire), déclarée en version 2.29.3.
- **Impact** : Le code de la dépendance alourdit le bundle livré à chaque utilisateur alors que des alternatives natives ou plus légères existent.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Remplacer moment par Intl, date-fns ou Day.js ; lodash par des fonctions natives ou des imports unitaires (lodash-es) ; jquery par les API DOM natives.

Preuve (secrets masqués) :

```json
"moment": "2.29.3",
```

### GREEN-03. Image trop lourde

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : public/img/avatars/membre-1.png (fichier entier)
- **Détecté par** : python
- **Description** : Image de 1.1 Mo (1104901 octets), au-delà du seuil de 500 Ko.
- **Impact** : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Redimensionner l'image à sa taille d'affichage, la compresser et la servir en WebP ou AVIF, avec loading="lazy" hors écran.

Preuve (secrets masqués) :

```
Taille mesurée : 1.1 Mo (1104901 octets), 700 x 700 px
```

### GREEN-04. Image trop lourde

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : public/img/avatars/membre-2.png (fichier entier)
- **Détecté par** : python
- **Description** : Image de 1.2 Mo (1278621 octets), au-delà du seuil de 500 Ko.
- **Impact** : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Redimensionner l'image à sa taille d'affichage, la compresser et la servir en WebP ou AVIF, avec loading="lazy" hors écran.

Preuve (secrets masqués) :

```
Taille mesurée : 1.2 Mo (1278621 octets), 700 x 700 px
```

### GREEN-05. Image trop lourde

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : public/img/avatars/membre-3.png (fichier entier)
- **Détecté par** : python
- **Description** : Image de 840 Ko (860522 octets), au-delà du seuil de 500 Ko.
- **Impact** : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Redimensionner l'image à sa taille d'affichage, la compresser et la servir en WebP ou AVIF, avec loading="lazy" hors écran.

Preuve (secrets masqués) :

```
Taille mesurée : 840 Ko (860522 octets), 700 x 700 px
```

### GREEN-06. Police externe chargée par la page

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : views/partials/entete.ejs, ligne 8
- **Détecté par** : python
- **Description** : Police chargée depuis un domaine externe : https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.css
- **Impact** : Requêtes supplémentaires vers un tiers à chaque visite, poids des fichiers de police et affichage retardé du texte.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Privilégier les polices système, sinon auto-héberger une seule police en WOFF2, réduite aux caractères et graisses utilisés.

Preuve (secrets masqués) :

```html
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.css">
```

### GREEN-07. Script externe chargé par la page

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : views/partials/entete.ejs, ligne 10
- **Détecté par** : python
- **Description** : Script chargé depuis un domaine externe : https://unpkg.com/leaflet@1.9.4/dist/leaflet.js
- **Impact** : Requête et exécution d'un script tiers à chaque visite : poids transféré, temps CPU et dépendance à un domaine externe.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Supprimer les scripts tiers non indispensables ; sinon les héberger localement, minifiés, chargés avec defer.

Preuve (secrets masqués) :

```html
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
```

## Problèmes suspectés (2)

### SEC-03. Requête SQL construite avec une variable

- **Axe** : Sécurité · **Sévérité** : Majeure · **Confiance** : moyenne
- **Emplacement** : routes/trajets.js, ligne 17
- **Détecté par** : python
- **Description** : Requête SQL assemblée par concaténation, template ou formatage avec une variable.
- **Impact** : Une valeur contrôlée par l'utilisateur peut modifier la requête : lecture, modification ou suppression de données (injection SQL).
- **Référence** : [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- **Correction recommandée** : Utiliser des requêtes paramétrées (placeholders ? ou $1, requêtes préparées de l'ORM) au lieu de la concaténation, des templates ou du formatage de chaîne.

Preuve (secrets masqués) :

```js
const sql = "SELECT t.*, m.prenom, m.telephone, m.email, m.avatar FROM trajets t JOIN membres m ON m.id = t.conducteur_id " +
```

Correction proposée :

```js
db.query("SELECT ... WHERE id = ?", [valeur]);
```

### A11Y-09. Structure non restituée : saut de niveau de titre ou étiquette non associée

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : moyenne
- **Emplacement** : views/index.ejs, ligne 27
- **Détecté par** : python, llm
- **Description** : Saut de niveau de titre : &lt;h1&gt; (ligne 5) suivi de &lt;h3&gt;.
- **Impact** : La navigation par titres d'un lecteur d'écran donne une structure incohérente.
- **Référence** : [WCAG 2.2 - 1.3.1 Information et relations (RGAA 9.1, 11.1)](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html)
- **Correction recommandée** : Respecter une hiérarchie de titres sans saut ; associer chaque étiquette à son champ avec for/id ou en englobant le champ dans &lt;label&gt;.

Preuve (secrets masqués) :

```html
<h3><%= t.depart %> → <%= t.arrivee %></h3>
```

Correction proposée :

```html
<h2><%= t.depart %> → <%= t.arrivee %></h2>
```

## Non-applicabilité

Les trois axes sont applicables à ce dépôt.

## Limites

### Sécurité

- Analyse statique par motifs (expressions régulières) : le flux de données n'est pas suivi d'un fichier à l'autre ; une variable non visible sur la ligne est signalée comme suspectée.
- Dépendances vulnérables (OSV), routes sans autorisation, CSRF et XSS ne sont pas couverts par cette version minimale de l'outil.

### Accessibilité

- Contraste (WCAG 1.4.3) mesuré seulement quand color et background-color sont écrits en dur dans la même règle CSS ; héritage et superposition réels non vérifiés. 3 règle(s) CSS avec une couleur de texte non mesurable statiquement (fond absent, variable, transparence) : à vérifier manuellement.
- Analyse statique du code source : le rendu réel dans le navigateur n'est pas vérifié.
- Focus visible, ordre de tabulation et gestionnaires JavaScript (addEventListener) ne sont pas vérifiés.
- Confirmation par le modèle local qwen3.5:4b : 5 constat(s) sur 9 soumis (option --llm).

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

Aucun fichier exclu de l'analyse n'a été signalé.
