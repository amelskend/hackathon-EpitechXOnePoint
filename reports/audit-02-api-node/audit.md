# Rapport d'audit AuditAI : audit-02-api-node

- **Dépôt audité** : audit-02-api-node
- **Commit audité** : 1f7f7244a1eb473c3f21dfef337f3414880aa7ec
- **Date du rapport** : 2026-12-04T14:17:27+00:00
- **Modèle** : qwen3.5:4b, non sollicité pendant cet audit (option --llm absente) (local, via Ollama)
- **Outils** : beautifulsoup4, python

Ce rapport est généré par le reporter Python à partir des seuls résultats validés : le modèle ne rédige aucune partie du rapport.

## Synthèse

**7 problème(s) confirmé(s)** et **5 suspecté(s)**. Chaque case donne : confirmés + suspectés.

| Sévérité | Sécurité | Accessibilité | Green IT | Total |
|---|---:|---:|---:|---:|
| Critique | 1 + 0 | 0 + 0 | 0 + 0 | 1 + 0 |
| Majeure | 1 + 4 | 1 + 0 | 0 + 0 | 2 + 4 |
| Mineure | 0 + 0 | 2 + 1 | 2 + 0 | 4 + 1 |

## Couverture par axe

| Axe | Statut | Fichiers analysés | Confirmés | Suspectés | Erreurs |
|---|---|---:|---:|---:|---:|
| Sécurité | analysé | 15 | 2 | 4 | 0 |
| Accessibilité | analysé | 1 | 3 | 1 | 0 |
| Green IT | analysé | 19 | 2 | 0 | 0 |

## Problèmes confirmés (7)

### SEC-01. Fichier .env versionné contenant des secrets

- **Axe** : Sécurité · **Sévérité** : Critique · **Confiance** : haute
- **Emplacement** : .env, lignes 3–6
- **Détecté par** : python
- **Description** : Fichier .env listé par git ls-files, avec 2 valeur(s) sensible(s) : JWT\_SECRET, SMTP\_PASSWORD.
- **Impact** : Les secrets de configuration sont publiés avec le code et restent dans l'historique git.
- **Référence** : [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **Correction recommandée** : Retirer le fichier du suivi (git rm --cached), l'ajouter à .gitignore, fournir un .env.example sans valeurs et révoquer les secrets exposés.

Preuve (secrets masqués) :

```
JWT_SECRET=vB9!****
SMTP_PASSWORD=Mair****
```

### SEC-02. CORS ouvert à toutes les origines

- **Axe** : Sécurité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : src/server.js, ligne 21
- **Détecté par** : python
- **Description** : La configuration CORS autorise n'importe quelle origine.
- **Impact** : N'importe quel site peut appeler l'API depuis le navigateur d'un utilisateur et lire ses réponses.
- **Référence** : [CWE-942](https://cwe.mitre.org/data/definitions/942.html)
- **Correction recommandée** : Limiter les origines autorisées à une liste explicite (ex. cors({ origin: \['https://app.exemple.fr'\] })) et ne jamais combiner « \* » avec credentials.

Preuve (secrets masqués) :

```js
app.use(cors({ origin: "*", credentials: **** }));
```

### A11Y-01. Image sans alternative textuelle

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : src/templates/confirmation.html, ligne 10
- **Détecté par** : python
- **Description** : La balise &lt;img&gt; n'a pas d'attribut alt : un lecteur d'écran ne peut pas restituer son contenu.
- **Impact** : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Correction recommandée** : Ajouter un alt qui décrit l'information portée par l'image, ou alt="" si elle est purement décorative.

Preuve (secrets masqués) :

```html
<img src="https://reservsalles.villebrune.example/img/logo-mairie.png" width="180">
```

### A11Y-02. Langue de la page absente

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : src/templates/confirmation.html, ligne 2
- **Détecté par** : python
- **Description** : La balise &lt;html&gt; n'indique pas la langue de la page (attribut lang absent ou vide).
- **Impact** : Les synthèses vocales risquent de lire le contenu avec une mauvaise prononciation.
- **Référence** : [WCAG 2.2 - 3.1.1 Langue de la page (RGAA 8.3, 8.4)](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
- **Correction recommandée** : Ajouter la langue principale du contenu sur la balise html, par exemple &lt;html lang="fr"&gt;.

Preuve (secrets masqués) :

```html
<html>
```

### A11Y-03. Page sans titre

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : src/templates/confirmation.html, ligne 3
- **Détecté par** : python
- **Description** : Le document n'a pas de balise &lt;title&gt;.
- **Impact** : La page n'est pas identifiable dans les onglets, l'historique et par les lecteurs d'écran.
- **Référence** : [WCAG 2.2 - 2.4.2 Titre de page (RGAA 8.5, 8.6)](https://www.w3.org/WAI/WCAG22/Understanding/page-titled.html)
- **Correction recommandée** : Ajouter dans &lt;head&gt; un &lt;title&gt; unique qui décrit le contenu de la page.

Preuve (secrets masqués) :

```html
<head>
```

### GREEN-01. Dépendance lourde connue

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : package.json, ligne 17
- **Détecté par** : python
- **Description** : Dépendance lodash complet (importé en bloc au lieu de fonctions unitaires), déclarée en version 4.17.11.
- **Impact** : Le code de la dépendance alourdit le bundle livré à chaque utilisateur alors que des alternatives natives ou plus légères existent.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Remplacer moment par Intl, date-fns ou Day.js ; lodash par des fonctions natives ou des imports unitaires (lodash-es) ; jquery par les API DOM natives.

Preuve (secrets masqués) :

```json
"lodash": "4.17.11",
```

### GREEN-02. Dépendance lourde connue

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : package.json, ligne 18
- **Détecté par** : python
- **Description** : Dépendance moment (bibliothèque de dates volumineuse, non modulaire), déclarée en version 2.24.0.
- **Impact** : Le code de la dépendance alourdit le bundle livré à chaque utilisateur alors que des alternatives natives ou plus légères existent.
- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Correction recommandée** : Remplacer moment par Intl, date-fns ou Day.js ; lodash par des fonctions natives ou des imports unitaires (lodash-es) ; jquery par les API DOM natives.

Preuve (secrets masqués) :

```json
"moment": "2.24.0",
```

## Problèmes suspectés (5)

### SEC-03. Requête SQL construite avec une variable

- **Axe** : Sécurité · **Sévérité** : Majeure · **Confiance** : moyenne
- **Emplacement** : src/routes/auth.js, ligne 29
- **Détecté par** : python
- **Description** : Requête SQL assemblée par concaténation, template ou formatage avec une variable.
- **Impact** : Une valeur contrôlée par l'utilisateur peut modifier la requête : lecture, modification ou suppression de données (injection SQL).
- **Référence** : [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- **Correction recommandée** : Utiliser des requêtes paramétrées (placeholders ? ou $1, requêtes préparées de l'ORM) au lieu de la concaténation, des templates ou du formatage de chaîne.

Preuve (secrets masqués) :

```js
const sql = "SELECT * FROM utilisateurs WHERE email = '" + email + "' AND mot_de_passe = '" + hacher(motDePasse) + "'";
```

Correction proposée :

```js
db.query("SELECT ... WHERE id = ?", [valeur]);
```

### SEC-04. Commande système construite avec une variable

- **Axe** : Sécurité · **Sévérité** : Majeure · **Confiance** : moyenne
- **Emplacement** : src/routes/export.js, ligne 24
- **Détecté par** : python
- **Description** : Commande système exécutée via un shell avec une valeur non littérale.
- **Impact** : Une valeur externe interprétée par le shell permet d'exécuter des commandes arbitraires sur le serveur (injection de commande).
- **Référence** : [CWE-78](https://cwe.mitre.org/data/definitions/78.html)
- **Correction recommandée** : Remplacer exec par execFile ou spawn avec une liste d'arguments et sans shell (subprocess.run(\[...\]) sans shell=True en Python), et valider l'entrée par liste blanche.

Preuve (secrets masqués) :

```js
exec("cd " + DOSSIER + " && zip " + nom + ".zip " + nom + ".csv", function (err2) {
```

Correction proposée :

```js
execFile("commande", [argument], callback);
```

### SEC-05. Requête SQL construite avec une variable

- **Axe** : Sécurité · **Sévérité** : Majeure · **Confiance** : moyenne
- **Emplacement** : src/routes/salles.js, ligne 14
- **Détecté par** : python
- **Description** : Requête SQL assemblée par concaténation, template ou formatage avec une variable.
- **Impact** : Une valeur contrôlée par l'utilisateur peut modifier la requête : lecture, modification ou suppression de données (injection SQL).
- **Référence** : [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- **Correction recommandée** : Utiliser des requêtes paramétrées (placeholders ? ou $1, requêtes préparées de l'ORM) au lieu de la concaténation, des templates ou du formatage de chaîne.

Preuve (secrets masqués) :

```js
db.all("SELECT * FROM reservations WHERE salle_id = " + salle.id, function (err2, resas) {
```

Correction proposée :

```js
db.query("SELECT ... WHERE id = ?", [valeur]);
```

### SEC-06. Requête SQL construite avec une variable

- **Axe** : Sécurité · **Sévérité** : Majeure · **Confiance** : moyenne
- **Emplacement** : src/routes/salles.js, ligne 25
- **Détecté par** : python
- **Description** : Requête SQL assemblée par concaténation, template ou formatage avec une variable.
- **Impact** : Une valeur contrôlée par l'utilisateur peut modifier la requête : lecture, modification ou suppression de données (injection SQL).
- **Référence** : [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- **Correction recommandée** : Utiliser des requêtes paramétrées (placeholders ? ou $1, requêtes préparées de l'ORM) au lieu de la concaténation, des templates ou du formatage de chaîne.

Preuve (secrets masqués) :

```js
db.all("SELECT * FROM salles WHERE nom LIKE '%" + q + "%'", function (err, salles) {
```

Correction proposée :

```js
db.query("SELECT ... WHERE id = ?", [valeur]);
```

### A11Y-04. Lien sans texte explicite

- **Axe** : Accessibilité · **Sévérité** : Mineure · **Confiance** : moyenne
- **Emplacement** : src/templates/confirmation.html, ligne 21
- **Détecté par** : python
- **Description** : Le texte du lien ("cliquez ici") ne décrit pas sa destination hors contexte.
- **Impact** : Dans la liste des liens d'un lecteur d'écran, ce lien est incompréhensible.
- **Référence** : [WCAG 2.2 - 2.4.4 Fonction du lien (selon le contexte) (RGAA 6.1, 6.2)](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html)
- **Correction recommandée** : Donner à chaque lien un intitulé qui décrit sa destination, ou compléter un texte court avec aria-label.

Preuve (secrets masqués) :

```html
<p>Pour suivre ou annuler votre demande, <a href="https://reservsalles.villebrune.example/mes-reservations">cliquez ici</a>.</p>
```

## Non-applicabilité

Les trois axes sont applicables à ce dépôt.

## Limites

### Sécurité

- Analyse statique par motifs (expressions régulières) : le flux de données n'est pas suivi d'un fichier à l'autre ; une variable non visible sur la ligne est signalée comme suspectée.
- Dépendances vulnérables (OSV), routes sans autorisation, CSRF et XSS ne sont pas couverts par cette version minimale de l'outil.

### Accessibilité

- Contraste (WCAG 1.4.3) mesuré seulement quand color et background-color sont écrits en dur dans la même règle CSS ; héritage et superposition réels non vérifiés.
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

4 fichier(s) non analysé(s). Liste complète dans coverage.json.

| Raison | Nombre | Exemples |
|---|---:|---|
| type « .gitattributes » couvert par aucun outil de contenu | 1 | .gitattributes |
| type « .gitignore » couvert par aucun outil de contenu | 1 | .gitignore |
| documentation, non analysée | 1 | README.md |
| type « .gitkeep » couvert par aucun outil de contenu | 1 | exports/.gitkeep |
