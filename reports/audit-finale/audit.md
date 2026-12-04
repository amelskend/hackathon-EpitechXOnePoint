# Rapport d'audit AuditAI : audit-finale

- **Dépôt audité** : audit-finale
- **Commit audité** : b2d17d7e7a46486c75c47cd8ca1350858c561af0
- **Date du rapport** : 2026-12-04T14:45:04+00:00
- **Modèle** : qwen3.5:4b (local, via Ollama)
- **Outils** : beautifulsoup4, llm, ollama qwen3.5:4b, python

Ce rapport est généré par le reporter Python à partir des seuls résultats validés : le modèle ne rédige aucune partie du rapport.

## Synthèse

**19 problème(s) confirmé(s)** et **2 suspecté(s)**. Chaque case donne : confirmés + suspectés.

| Sévérité | Sécurité | Accessibilité | Green IT | Total |
|---|---:|---:|---:|---:|
| Critique | 3 + 0 | 0 + 0 | 0 + 0 | 3 + 0 |
| Majeure | 1 + 1 | 4 + 0 | 1 + 0 | 6 + 1 |
| Mineure | 0 + 0 | 4 + 1 | 6 + 0 | 10 + 1 |

**Niveau de risque : Élevé** (au moins un problème critique confirmé). Règle : Élevé si au moins un critique confirmé, Modéré si au moins un majeur confirmé, Faible si uniquement des mineurs confirmés ; les problèmes suspectés ne comptent pas.

Tableau de bord visuel : `dashboard.html` (même dossier). Plan de correction : section « Axes d'amélioration ».

## Vue d'ensemble des problèmes

| ID | Sévérité | Statut | Axe | Problème | Emplacement |
|---|---|---|---|---|---|
| SEC-01 | Critique | confirmé | Sécurité | Fichier .env versionné contenant des secrets | .env, ligne 2 |
| SEC-02 | Critique | confirmé | Sécurité | Mot de passe haché avec un algorithme rapide ou un coût trop faible | routes/compte.js, ligne 8 |
| SEC-03 | Critique | confirmé | Sécurité | Exécution dynamique de code (eval, exec, new Function) | routes/trajets.js, ligne 23 |
| SEC-04 | Majeure | confirmé | Sécurité | Cookie sensible sans attribut Secure | server.js, ligne 17 |
| A11Y-01 | Majeure | confirmé | Accessibilité | Contraste du texte insuffisant | public/css/style.css, lignes 65–70 |
| A11Y-02 | Majeure | confirmé | Accessibilité | Champ de formulaire sans étiquette ni instruction | views/index.ejs, ligne 10 |
| A11Y-03 | Majeure | confirmé | Accessibilité | Image sans alternative textuelle | views/index.ejs, ligne 25 |
| A11Y-04 | Majeure | confirmé | Accessibilité | Composant sans nom accessible ou sans rôle | views/trajet.ejs, ligne 16 |
| GREEN-01 | Majeure | confirmé | Green IT | Image trop lourde | public/img/campus.png (fichier entier) |
| A11Y-05 | Mineure | confirmé | Accessibilité | Champ de formulaire sans étiquette ni instruction | views/index.ejs, ligne 9 |
| A11Y-06 | Mineure | confirmé | Accessibilité | Langue de la page absente | views/partials/entete.ejs, ligne 2 |
| A11Y-07 | Mineure | confirmé | Accessibilité | Lien sans texte explicite | views/partials/entete.ejs, ligne 16 |
| A11Y-08 | Mineure | confirmé | Accessibilité | Lien sans texte explicite | views/partials/entete.ejs, ligne 17 |
| GREEN-02 | Mineure | confirmé | Green IT | Dépendance lourde connue | package.json, ligne 15 |
| GREEN-03 | Mineure | confirmé | Green IT | Image trop lourde | public/img/avatars/membre-1.png (fichier entier) |
| GREEN-04 | Mineure | confirmé | Green IT | Image trop lourde | public/img/avatars/membre-2.png (fichier entier) |
| GREEN-05 | Mineure | confirmé | Green IT | Image trop lourde | public/img/avatars/membre-3.png (fichier entier) |
| GREEN-06 | Mineure | confirmé | Green IT | Police externe chargée par la page | views/partials/entete.ejs, ligne 8 |
| GREEN-07 | Mineure | confirmé | Green IT | Script externe chargé par la page | views/partials/entete.ejs, ligne 10 |
| SEC-05 | Majeure | suspecté | Sécurité | Requête SQL construite avec une variable | routes/trajets.js, ligne 17 |
| A11Y-09 | Mineure | suspecté | Accessibilité | Structure non restituée : saut de niveau de titre ou étiquette non associée | views/index.ejs, ligne 27 |

## Couverture par axe

| Axe | Statut | Fichiers analysés | Confirmés | Suspectés | Erreurs |
|---|---|---:|---:|---:|---:|
| Sécurité | analysé | 11 | 4 | 1 | 0 |
| Accessibilité | analysé | 5 | 8 | 1 | 0 |
| Green IT | analysé | 20 | 7 | 0 | 0 |

## Problèmes confirmés (19)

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

### SEC-02. Mot de passe haché avec un algorithme rapide ou un coût trop faible

- **Axe** : Sécurité · **Sévérité** : Critique · **Confiance** : haute
- **Emplacement** : routes/compte.js, ligne 8
- **Détecté par** : python
- **Description** : Mot de passe haché avec SHA1, algorithme rapide sans coût de calcul (sur la ligne même).
- **Impact** : En cas de fuite de la base, les mots de passe sont retrouvés en quelques minutes par force brute ou tables précalculées.
- **Référence** : [CWE-916](https://cwe.mitre.org/data/definitions/916.html)
- **Correction recommandée** : Hacher les mots de passe avec Argon2id, scrypt ou bcrypt (coût d'au moins 10, sel automatique) ; ne jamais utiliser MD5, SHA-1 ou SHA-2 seuls pour un mot de passe.

Preuve (secrets masqués) :

```js
return crypto.createHash("sha1").update(mdp).digest("hex");
```

Correction proposée :

```js
const empreinte = await bcrypt.hash(motDePasse, 12);
```

### SEC-03. Exécution dynamique de code (eval, exec, new Function)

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

### SEC-04. Cookie sensible sans attribut Secure

- **Axe** : Sécurité · **Sévérité** : Majeure · **Confiance** : moyenne
- **Emplacement** : server.js, ligne 17
- **Détecté par** : python
- **Description** : Option secure explicitement désactivée sur un cookie.
- **Impact** : Le cookie de session peut être envoyé en HTTP non chiffré et intercepté sur le réseau.
- **Référence** : [CWE-614](https://cwe.mitre.org/data/definitions/614.html)
- **Correction recommandée** : Poser secure: true sur les cookies de session en production (express-session : cookie: { secure: true }, avec app.set('trust proxy', 1) derrière un proxy).

Preuve (secrets masqués) :

```js
cookie: { secure: false, httpOnly: false },
```

Correction proposée :

```js
cookie: { httpOnly: true, secure: true, sameSite: "lax" }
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

### SEC-05. Requête SQL construite avec une variable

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

## Axes d'amélioration

Les problèmes sont regroupés par type et classés par priorité : **P1 Immédiat** (critique), **P2 Court terme** (majeur), **P3 À planifier** (mineur). Un problème suspecté est à vérifier avant d'être corrigé. Corriger un type de problème traite toutes ses occurrences.

| Priorité | Axe | Action | Occurrences | Fichiers |
|---|---|---|---:|---:|
| P1 Immédiat | Sécurité | 1. Fichier .env versionné contenant des secrets | 1 (1 confirmé(s)) | 1 |
| P1 Immédiat | Sécurité | 2. Mot de passe haché avec un algorithme rapide ou un coût trop faible | 1 (1 confirmé(s)) | 1 |
| P1 Immédiat | Sécurité | 3. Exécution dynamique de code (eval, exec, new Function) | 1 (1 confirmé(s)) | 1 |
| P2 Court terme | Green IT | 4. Image trop lourde | 4 (4 confirmé(s)) | 4 |
| P2 Court terme | Accessibilité | 5. Champ de formulaire sans étiquette ni instruction | 2 (2 confirmé(s)) | 1 |
| P2 Court terme | Sécurité | 6. Cookie sensible sans attribut Secure | 1 (1 confirmé(s)) | 1 |
| P2 Court terme | Accessibilité | 7. Contraste du texte insuffisant | 1 (1 confirmé(s)) | 1 |
| P2 Court terme | Accessibilité | 8. Image sans alternative textuelle | 1 (1 confirmé(s)) | 1 |
| P2 Court terme | Accessibilité | 9. Composant sans nom accessible ou sans rôle | 1 (1 confirmé(s)) | 1 |
| P2 Court terme | Sécurité | 10. Requête SQL construite avec une variable | 1 (0 confirmé(s)) | 1 |
| P3 À planifier | Accessibilité | 11. Lien sans texte explicite | 2 (2 confirmé(s)) | 1 |
| P3 À planifier | Accessibilité | 12. Langue de la page absente | 1 (1 confirmé(s)) | 1 |
| P3 À planifier | Green IT | 13. Dépendance lourde connue | 1 (1 confirmé(s)) | 1 |
| P3 À planifier | Green IT | 14. Police externe chargée par la page | 1 (1 confirmé(s)) | 1 |
| P3 À planifier | Green IT | 15. Script externe chargé par la page | 1 (1 confirmé(s)) | 1 |
| P3 À planifier | Accessibilité | 16. Structure non restituée : saut de niveau de titre ou étiquette non associée | 1 (0 confirmé(s)) | 1 |

### P1 : Immédiat (problèmes critiques : à corriger avant toute mise en production)

#### 1. Fichier .env versionné contenant des secrets (Sécurité)

- **Occurrences** : 1 (1 confirmée(s), 0 suspectée(s)) dans 1 fichier(s) : SEC-01
- **Pourquoi** : Les secrets de configuration sont publiés avec le code et restent dans l'historique git.
- **Que faire** : Retirer le fichier du suivi (git rm --cached), l'ajouter à .gitignore, fournir un .env.example sans valeurs et révoquer les secrets exposés.
- **Référence** : [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **Où** :
  - .env, ligne 2 (SEC-01)

#### 2. Mot de passe haché avec un algorithme rapide ou un coût trop faible (Sécurité)

- **Occurrences** : 1 (1 confirmée(s), 0 suspectée(s)) dans 1 fichier(s) : SEC-02
- **Pourquoi** : En cas de fuite de la base, les mots de passe sont retrouvés en quelques minutes par force brute ou tables précalculées.
- **Que faire** : Hacher les mots de passe avec Argon2id, scrypt ou bcrypt (coût d'au moins 10, sel automatique) ; ne jamais utiliser MD5, SHA-1 ou SHA-2 seuls pour un mot de passe.
- **Référence** : [CWE-916](https://cwe.mitre.org/data/definitions/916.html)
- **Où** :
  - routes/compte.js, ligne 8 (SEC-02)

Exemple de correction :

```js
const empreinte = await bcrypt.hash(motDePasse, 12);
```

#### 3. Exécution dynamique de code (eval, exec, new Function) (Sécurité)

- **Occurrences** : 1 (1 confirmée(s), 0 suspectée(s)) dans 1 fichier(s) : SEC-03
- **Pourquoi** : Si la chaîne évaluée contient une donnée externe, un attaquant peut exécuter du code arbitraire sur le serveur ou dans le navigateur.
- **Que faire** : Supprimer eval, exec et new Function ; utiliser JSON.parse, ast.literal\_eval ou une table de correspondance explicite des opérations autorisées.
- **Référence** : [CWE-95](https://cwe.mitre.org/data/definitions/95.html)
- **Où** :
  - routes/trajets.js, ligne 23 (SEC-03)

### P2 : Court terme (problèmes majeurs : à corriger dans le prochain cycle de développement)

#### 4. Image trop lourde (Green IT)

- **Occurrences** : 4 (4 confirmée(s), 0 suspectée(s)) dans 4 fichier(s) : GREEN-01, GREEN-03, GREEN-04, GREEN-05
- **Pourquoi** : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Que faire** : Redimensionner l'image à sa taille d'affichage, la compresser et la servir en WebP ou AVIF, avec loading="lazy" hors écran.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Où** :
  - public/img/campus.png (fichier entier) (GREEN-01)
  - public/img/avatars/membre-1.png (fichier entier) (GREEN-03)
  - public/img/avatars/membre-2.png (fichier entier) (GREEN-04)
  - public/img/avatars/membre-3.png (fichier entier) (GREEN-05)

#### 5. Champ de formulaire sans étiquette ni instruction (Accessibilité)

- **Occurrences** : 2 (2 confirmée(s), 0 suspectée(s)) dans 1 fichier(s) : A11Y-02, A11Y-05
- **Pourquoi** : Une personne utilisant un lecteur d'écran ne sait pas quoi saisir dans ce champ.
- **Que faire** : Ajouter un &lt;label&gt; visible associé au champ ; garder le placeholder seulement comme exemple de saisie.
- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Où** :
  - views/index.ejs, ligne 10 (A11Y-02)
  - views/index.ejs, ligne 9 (A11Y-05)

Exemple de correction :

```html
<select name="filtre" id="filtre">
      <option value="">Tous les trajets</option>
      <option value="trajet.prix <= 3">3 € ou moins</option>
      <option value="trajet.places >= 2">Au moins 2 places</option>
    </select>
    <label for="filtre">Filtre de recherche</label>
```

#### 6. Cookie sensible sans attribut Secure (Sécurité)

- **Occurrences** : 1 (1 confirmée(s), 0 suspectée(s)) dans 1 fichier(s) : SEC-04
- **Pourquoi** : Le cookie de session peut être envoyé en HTTP non chiffré et intercepté sur le réseau.
- **Que faire** : Poser secure: true sur les cookies de session en production (express-session : cookie: { secure: true }, avec app.set('trust proxy', 1) derrière un proxy).
- **Référence** : [CWE-614](https://cwe.mitre.org/data/definitions/614.html)
- **Où** :
  - server.js, ligne 17 (SEC-04)

Exemple de correction :

```js
cookie: { httpOnly: true, secure: true, sameSite: "lax" }
```

#### 7. Contraste du texte insuffisant (Accessibilité)

- **Occurrences** : 1 (1 confirmée(s), 0 suspectée(s)) dans 1 fichier(s) : A11Y-01
- **Pourquoi** : Le texte est difficile à lire pour les personnes malvoyantes ou en plein soleil.
- **Que faire** : Choisir des couleurs de texte et de fond qui atteignent au moins 4.5:1 (3:1 pour un grand texte).
- **Référence** : [WCAG 2.2 - 1.4.3 Contraste minimum (RGAA 3.2)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- **Où** :
  - public/css/style.css, lignes 65–70 (A11Y-01)

Exemple de correction :

```css
.bouton {
  display: inline-block;
  padding: 0.6rem 1.2rem;
  background: #8bc34a;
  color: #000;
  text-decoration: none;
}
```

#### 8. Image sans alternative textuelle (Accessibilité)

- **Occurrences** : 1 (1 confirmée(s), 0 suspectée(s)) dans 1 fichier(s) : A11Y-03
- **Pourquoi** : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Que faire** : Ajouter un alt qui décrit l'information portée par l'image, ou alt="" si elle est purement décorative.
- **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Où** :
  - views/index.ejs, ligne 25 (A11Y-03)

Exemple de correction :

```html
<img src="/public/img/avatars/<%= t.avatar %>" class="avatar" alt="Photo de <%= t.prenom %>">
```

#### 9. Composant sans nom accessible ou sans rôle (Accessibilité)

- **Occurrences** : 1 (1 confirmée(s), 0 suspectée(s)) dans 1 fichier(s) : A11Y-04
- **Pourquoi** : Une personne utilisant un lecteur d'écran ne sait pas ce que contient le cadre.
- **Que faire** : Donner un texte visible ou un aria-label au bouton, un title à l'iframe, et un role et des états ARIA aux composants personnalisés (ou utiliser l'élément HTML natif).
- **Référence** : [WCAG 2.2 - 4.1.2 Nom, rôle et valeur (RGAA 7.1, 11.9)](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html)
- **Où** :
  - views/trajet.ejs, ligne 16 (A11Y-04)

#### 10. Requête SQL construite avec une variable (Sécurité)

- **Occurrences** : 1 (0 confirmée(s), 1 suspectée(s)) dans 1 fichier(s) : SEC-05
- **Pourquoi** : Une valeur contrôlée par l'utilisateur peut modifier la requête : lecture, modification ou suppression de données (injection SQL).
- **Que faire** : Utiliser des requêtes paramétrées (placeholders ? ou $1, requêtes préparées de l'ORM) au lieu de la concaténation, des templates ou du formatage de chaîne.
- **Référence** : [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- **Où** :
  - routes/trajets.js, ligne 17 (SEC-05) : à vérifier

Exemple de correction :

```js
db.query("SELECT ... WHERE id = ?", [valeur]);
```

### P3 : À planifier (problèmes mineurs : à intégrer à la maintenance courante)

#### 11. Lien sans texte explicite (Accessibilité)

- **Occurrences** : 2 (2 confirmée(s), 0 suspectée(s)) dans 1 fichier(s) : A11Y-07, A11Y-08
- **Pourquoi** : Un lecteur d'écran annonce seulement « lien », sans indiquer sa destination.
- **Que faire** : Donner à chaque lien un intitulé qui décrit sa destination, ou compléter un texte court avec aria-label.
- **Référence** : [WCAG 2.2 - 2.4.4 Fonction du lien (selon le contexte) (RGAA 6.1, 6.2)](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html)
- **Où** :
  - views/partials/entete.ejs, ligne 16 (A11Y-07)
  - views/partials/entete.ejs, ligne 17 (A11Y-08)

#### 12. Langue de la page absente (Accessibilité)

- **Occurrences** : 1 (1 confirmée(s), 0 suspectée(s)) dans 1 fichier(s) : A11Y-06
- **Pourquoi** : Les synthèses vocales risquent de lire le contenu avec une mauvaise prononciation.
- **Que faire** : Ajouter la langue principale du contenu sur la balise html, par exemple &lt;html lang="fr"&gt;.
- **Référence** : [WCAG 2.2 - 3.1.1 Langue de la page (RGAA 8.3, 8.4)](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
- **Où** :
  - views/partials/entete.ejs, ligne 2 (A11Y-06)

#### 13. Dépendance lourde connue (Green IT)

- **Occurrences** : 1 (1 confirmée(s), 0 suspectée(s)) dans 1 fichier(s) : GREEN-02
- **Pourquoi** : Le code de la dépendance alourdit le bundle livré à chaque utilisateur alors que des alternatives natives ou plus légères existent.
- **Que faire** : Remplacer moment par Intl, date-fns ou Day.js ; lodash par des fonctions natives ou des imports unitaires (lodash-es) ; jquery par les API DOM natives.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Où** :
  - package.json, ligne 15 (GREEN-02)

#### 14. Police externe chargée par la page (Green IT)

- **Occurrences** : 1 (1 confirmée(s), 0 suspectée(s)) dans 1 fichier(s) : GREEN-06
- **Pourquoi** : Requêtes supplémentaires vers un tiers à chaque visite, poids des fichiers de police et affichage retardé du texte.
- **Que faire** : Privilégier les polices système, sinon auto-héberger une seule police en WOFF2, réduite aux caractères et graisses utilisés.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Où** :
  - views/partials/entete.ejs, ligne 8 (GREEN-06)

#### 15. Script externe chargé par la page (Green IT)

- **Occurrences** : 1 (1 confirmée(s), 0 suspectée(s)) dans 1 fichier(s) : GREEN-07
- **Pourquoi** : Requête et exécution d'un script tiers à chaque visite : poids transféré, temps CPU et dépendance à un domaine externe.
- **Que faire** : Supprimer les scripts tiers non indispensables ; sinon les héberger localement, minifiés, chargés avec defer.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Où** :
  - views/partials/entete.ejs, ligne 10 (GREEN-07)

#### 16. Structure non restituée : saut de niveau de titre ou étiquette non associée (Accessibilité)

- **Occurrences** : 1 (0 confirmée(s), 1 suspectée(s)) dans 1 fichier(s) : A11Y-09
- **Pourquoi** : La navigation par titres d'un lecteur d'écran donne une structure incohérente.
- **Que faire** : Respecter une hiérarchie de titres sans saut ; associer chaque étiquette à son champ avec for/id ou en englobant le champ dans &lt;label&gt;.
- **Référence** : [WCAG 2.2 - 1.3.1 Information et relations (RGAA 9.1, 11.1)](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html)
- **Où** :
  - views/index.ejs, ligne 27 (A11Y-09) : à vérifier

Exemple de correction :

```html
<h2><%= t.depart %> → <%= t.arrivee %></h2>
```

### Pour compléter l'audit

- 8 fichier(s) n'ont été lus par aucun outil de contenu : voir « Fichiers non analysés » pour les types à couvrir.
- Vérifier manuellement les problèmes suspectés (marqués « à vérifier ») avant correction.
- Relancer `python main.py --repo <dépôt>` après les corrections pour vérifier leur effet.

## Non-applicabilité

Les trois axes sont applicables à ce dépôt.

## Limites

### Sécurité

- Analyse statique par motifs (expressions régulières) : le flux de données n'est pas suivi d'un fichier à l'autre ; une variable non visible sur la ligne est signalée comme suspectée.
- Dépendances vulnérables (OSV), routes sans autorisation, accès aux ressources d'autrui (IDOR) et CSRF ne sont pas couverts par cette version de l'outil.
- XSS : seules les insertions HTML en JavaScript sont vérifiées (innerHTML, outerHTML, insertAdjacentHTML, document.write, dangerouslySetInnerHTML) ; les sorties de templates non échappées ne le sont pas.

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

8 fichier(s) non analysé(s). Liste complète dans coverage.json.

| Raison | Nombre | Exemples |
|---|---:|---|
| type « .gitattributes » couvert par aucun outil de contenu | 1 | .gitattributes |
| type « .gitignore » couvert par aucun outil de contenu | 1 | .gitignore |
| documentation, non analysée | 1 | README.md |
| image : poids mesuré par Green IT, contenu non analysé | 5 | public/img/avatars/membre-1.png, public/img/avatars/membre-2.png, public/img/avatars/membre-3.png |
