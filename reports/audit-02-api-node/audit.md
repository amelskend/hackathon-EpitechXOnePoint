# Rapport d'audit AuditAI : audit-02-api-node

- **Dépôt audité** : audit-02-api-node
- **Commit audité** : 1f7f7244a1eb473c3f21dfef337f3414880aa7ec
- **Date du rapport** : 2026-12-04T14:58:38+00:00
- **Modèle** : qwen3.5:4b, non sollicité pendant cet audit (option --llm absente) (local, via Ollama)
- **Outils** : beautifulsoup4, python
- **Tableau de bord** : `dashboard.html` (même dossier)

Ce rapport est généré par le reporter Python à partir des seuls résultats validés et des catalogues `knowledge/` : le modèle ne rédige aucune partie du rapport.

## Résumé exécutif

1. État global : risque élevé (au moins un problème critique confirmé). 13 problème(s) détecté(s), dont 8 confirmé(s) : 2 critique(s), 6 majeur(s), 5 mineur(s) ; 3 axe(s) sur 3 analysé(s) sans erreur.
2. Risque n°1 : 1 × Fichier .env versionné contenant des secrets (Sécurité, critique). Le fichier .env contient les mots de passe de l'application : le publier revient à donner les clés.
3. Risque n°2 : 1 × Mot de passe haché avec un algorithme rapide ou un coût trop faible (Sécurité, critique). Si la base fuite, des mots de passe hachés trop rapidement sont retrouvés en quelques minutes.
4. Risque n°3 : 1 × CORS ouvert à toutes les origines (Sécurité, majeure). N'importe quel site peut interroger l'API au nom de l'utilisateur connecté et lire ses réponses.
5. Première action : Révoquer et régénérer chaque secret du fichier. (concerne : .env).

## Synthèse

**8 problème(s) confirmé(s)** et **5 suspecté(s)**. **Niveau de risque : Élevé** (règle : Élevé si au moins un critique confirmé, Modéré si au moins un majeur confirmé, Faible si uniquement des mineurs confirmés). Chaque case donne : confirmés + suspectés.

| Sévérité | Sécurité | Accessibilité | Green IT | Total |
|---|---:|---:|---:|---:|
| Critique | 2 + 0 | 0 + 0 | 0 + 0 | 2 + 0 |
| Majeure | 1 + 4 | 1 + 0 | 0 + 0 | 2 + 4 |
| Mineure | 0 + 0 | 2 + 1 | 2 + 0 | 4 + 1 |

## Plan d'amélioration

Constats regroupés par règle. **Tout de suite** : critiques, et majeurs à effort faible ; **Cette semaine** : autres majeurs ; **Plus tard** : mineurs. Corriger une règle traite toutes ses occurrences.

| Tout de suite (5) | Cette semaine (1) | Plus tard (4) |
|---|---|---|
| 1 × Fichier .env versionné contenant des secrets (effort faible) | 1 × Commande système construite avec une variable (effort moyen) | 2 × Dépendance lourde connue (effort moyen) |
| 1 × Mot de passe haché avec un algorithme rapide ou un coût trop faible (effort moyen) |  | 1 × Langue de la page absente (effort faible) |
| 1 × CORS ouvert à toutes les origines (effort faible) |  | 1 × Page sans titre (effort faible) |
| 1 × Image sans alternative textuelle (effort faible) |  | 1 × Lien sans texte explicite (effort faible) |
| 3 × Requête SQL construite avec une variable (effort faible) |  |  |

### Tout de suite (problèmes critiques, et majeurs à effort faible)

#### 1 × Fichier .env versionné contenant des secrets (Sécurité, critique)

- **Où** : .env
- **Pourquoi** : Le fichier .env contient les mots de passe de l'application : le publier revient à donner les clés.
- **Effort** : faible · **Référence** : [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **Constats** : SEC-01 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Révoquer et régénérer chaque secret du fichier.
  2. Retirer le fichier du suivi (git rm --cached .env) et l'ajouter à .gitignore.
  3. Fournir un .env.example avec des valeurs fictives.

#### 1 × Mot de passe haché avec un algorithme rapide ou un coût trop faible (Sécurité, critique)

- **Où** : src/routes/auth.js
- **Pourquoi** : Si la base fuite, des mots de passe hachés trop rapidement sont retrouvés en quelques minutes.
- **Effort** : moyen · **Référence** : [CWE-916](https://cwe.mitre.org/data/definitions/916.html)
- **Constats** : SEC-02 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Hacher avec bcrypt (coût 12) ou Argon2id.
  2. Re-hacher chaque mot de passe à la prochaine connexion réussie.
  3. Ne plus utiliser MD5 ou SHA seuls pour un mot de passe.

#### 1 × CORS ouvert à toutes les origines (Sécurité, majeure)

- **Où** : src/server.js
- **Pourquoi** : N'importe quel site peut interroger l'API au nom de l'utilisateur connecté et lire ses réponses.
- **Effort** : faible · **Référence** : [CWE-942](https://cwe.mitre.org/data/definitions/942.html)
- **Constats** : SEC-03 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Lister explicitement les domaines autorisés.
  2. Ne jamais combiner origin « \* » avec credentials: \*\*\*\*

#### 1 × Image sans alternative textuelle (Accessibilité, majeure)

- **Où** : src/templates/confirmation.html
- **Pourquoi** : Une personne aveugle n'entend rien à la place de l'image : l'information qu'elle porte est perdue.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Constats** : A11Y-01 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Repérer chaque image signalée.
  2. Ajouter un attribut alt qui dit ce que l'image apporte (pas « image de… »).
  3. Mettre alt="" si l'image est purement décorative.

#### 3 × Requête SQL construite avec une variable (Sécurité, majeure)

- **Où** : src/routes/salles.js (2), src/routes/auth.js
- **Pourquoi** : Un attaquant peut modifier la requête en tapant du SQL dans un champ : lire, modifier ou effacer la base.
- **Effort** : faible · **Référence** : [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- **Constats** : SEC-04, SEC-06, SEC-07 (0 confirmé(s), 3 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Remplacer la concaténation par une requête paramétrée (? ou $1).
  2. Passer les valeurs dans un tableau séparé.
  3. Tester avec une valeur contenant une apostrophe.

### Cette semaine (autres problèmes majeurs)

#### 1 × Commande système construite avec une variable (Sécurité, majeure)

- **Où** : src/routes/export.js
- **Pourquoi** : Une valeur externe passée au shell permet d'exécuter n'importe quelle commande sur le serveur.
- **Effort** : moyen · **Référence** : [CWE-78](https://cwe.mitre.org/data/definitions/78.html)
- **Constats** : SEC-05 (0 confirmé(s), 1 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Remplacer exec par execFile avec une liste d'arguments.
  2. Valider la valeur par liste blanche (lettres, chiffres, tirets).

### Plus tard (problèmes mineurs)

#### 2 × Dépendance lourde connue (Green IT, mineure)

- **Où** : package.json (2)
- **Pourquoi** : Une bibliothèque volumineuse alourdit le code envoyé à chaque utilisateur alors qu'une alternative légère existe.
- **Effort** : moyen · **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Constats** : GREEN-01, GREEN-02 (2 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Identifier les fonctions réellement utilisées.
  2. Les remplacer par des API natives (Intl, fetch, querySelector) ou une bibliothèque légère.
  3. Retirer la dépendance de package.json.

#### 1 × Langue de la page absente (Accessibilité, mineure)

- **Où** : src/templates/confirmation.html
- **Pourquoi** : Sans langue déclarée, la synthèse vocale lit le français avec une prononciation étrangère.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 3.1.1 Langue de la page (RGAA 8.3, 8.4)](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
- **Constats** : A11Y-02 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Ajouter l'attribut lang sur la balise &lt;html&gt;.
  2. Vérifier que chaque page l'a (gabarit commun).

#### 1 × Page sans titre (Accessibilité, mineure)

- **Où** : src/templates/confirmation.html
- **Pourquoi** : Sans titre, la page ne peut pas être identifiée dans les onglets, l'historique ou par le lecteur d'écran.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 2.4.2 Titre de page (RGAA 8.5, 8.6)](https://www.w3.org/WAI/WCAG22/Understanding/page-titled.html)
- **Constats** : A11Y-03 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Ajouter une balise &lt;title&gt; dans &lt;head&gt;.
  2. Y écrire le sujet de la page puis le nom du site.

#### 1 × Lien sans texte explicite (Accessibilité, mineure)

- **Où** : src/templates/confirmation.html
- **Pourquoi** : « Cliquez ici » ou un lien vide ne dit pas où il mène quand on le lit hors de son contexte.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 2.4.4 Fonction du lien (selon le contexte) (RGAA 6.1, 6.2)](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html)
- **Constats** : A11Y-04 (0 confirmé(s), 1 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Réécrire le texte du lien pour qu'il décrive sa destination.
  2. Pour un lien en icône, ajouter un aria-label explicite.

## Problèmes confirmés (8)

### SEC-01 · Critique · Sécurité : Fichier .env versionné contenant des secrets

- **Problème** : Fichier .env listé par git ls-files, avec 2 valeur(s) sensible(s) : JWT\_SECRET, SMTP\_PASSWORD.
- **Pourquoi c'est important** : Le fichier .env contient les mots de passe de l'application : le publier revient à donner les clés. Conséquence : Les secrets de configuration sont publiés avec le code et restent dans l'historique git.
- **Qui est touché** : L'organisation (accès à ses services, coûts), et les utilisateurs dont les données sont protégées par ce secret.
- **Où** : .env, lignes 3–6

Extrait (secrets masqués) :

```
JWT_SECRET=vB9!****
SMTP_PASSWORD=Mair****
```

**Comment corriger** :

1. Révoquer et régénérer chaque secret du fichier.
2. Retirer le fichier du suivi (git rm --cached .env) et l'ajouter à .gitignore.
3. Fournir un .env.example avec des valeurs fictives.

Avant :

```
# .env (versionné)
JWT_SECRET=****
```

Après :

```
# .env.example (versionné)
JWT_SECRET=a-re****
```

- **Référence** : [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité critique, confiance haute, détecté par python)

### SEC-02 · Critique · Sécurité : Mot de passe haché avec un algorithme rapide ou un coût trop faible

- **Problème** : Mot de passe haché avec MD5, algorithme rapide sans coût de calcul (sur la ligne même).
- **Pourquoi c'est important** : Si la base fuite, des mots de passe hachés trop rapidement sont retrouvés en quelques minutes. Conséquence : En cas de fuite de la base, les mots de passe sont retrouvés en quelques minutes par force brute ou tables précalculées.
- **Qui est touché** : Tous les utilisateurs inscrits, et leurs autres comptes s'ils réutilisent le même mot de passe.
- **Où** : src/routes/auth.js, ligne 11

Extrait (secrets masqués) :

```js
return crypto.createHash("md5").update(motDePasse).digest("hex");
```

**Comment corriger** :

1. Hacher avec bcrypt (coût 12) ou Argon2id.
2. Re-hacher chaque mot de passe à la prochaine connexion réussie.
3. Ne plus utiliser MD5 ou SHA seuls pour un mot de passe.

Avant :

```js
crypto.createHash("md5").update(motDePasse).digest("hex")
```

Après :

```js
await bcrypt.hash(motDePasse, 12)
```

Correction proposée pour ce constat (suggested_fix) :

```js
const empreinte = await bcrypt.hash(motDePasse, 12);
```

- **Référence** : [CWE-916](https://cwe.mitre.org/data/definitions/916.html)
- **Effort** : moyen
- **Statut** : confirmé (sévérité critique, confiance haute, détecté par python)

### SEC-03 · Majeure · Sécurité : CORS ouvert à toutes les origines

- **Problème** : La configuration CORS autorise n'importe quelle origine.
- **Pourquoi c'est important** : N'importe quel site peut interroger l'API au nom de l'utilisateur connecté et lire ses réponses. Conséquence : N'importe quel site peut appeler l'API depuis le navigateur d'un utilisateur et lire ses réponses.
- **Qui est touché** : Les utilisateurs connectés et leurs données.
- **Où** : src/server.js, ligne 21

Extrait (secrets masqués) :

```js
app.use(cors({ origin: "*", credentials: **** }));
```

**Comment corriger** :

1. Lister explicitement les domaines autorisés.
2. Ne jamais combiner origin « \* » avec credentials: \*\*\*\*

Avant :

```js
app.use(cors({ origin: "*", credentials: **** }));
```

Après :

```js
app.use(cors({ origin: ["https://app.exemple.fr"], credentials: **** }));
```

- **Référence** : [CWE-942](https://cwe.mitre.org/data/definitions/942.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité majeure, confiance haute, détecté par python)

### A11Y-01 · Majeure · Accessibilité : Image sans alternative textuelle

- **Problème** : La balise &lt;img&gt; n'a pas d'attribut alt : un lecteur d'écran ne peut pas restituer son contenu.
- **Pourquoi c'est important** : Une personne aveugle n'entend rien à la place de l'image : l'information qu'elle porte est perdue. Conséquence : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Qui est touché** : Personnes aveugles ou malvoyantes qui utilisent un lecteur d'écran.
- **Où** : src/templates/confirmation.html, ligne 10

Extrait (secrets masqués) :

```html
<img src="https://reservsalles.villebrune.example/img/logo-mairie.png" width="180">
```

**Comment corriger** :

1. Repérer chaque image signalée.
2. Ajouter un attribut alt qui dit ce que l'image apporte (pas « image de… »).
3. Mettre alt="" si l'image est purement décorative.

Avant :

```html
<img src="logo.png">
```

Après :

```html
<img src="logo.png" alt="Boulangerie Dupont, accueil">
```

- **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité majeure, confiance haute, détecté par python)

### A11Y-02 · Mineure · Accessibilité : Langue de la page absente

- **Problème** : La balise &lt;html&gt; n'indique pas la langue de la page (attribut lang absent ou vide).
- **Pourquoi c'est important** : Sans langue déclarée, la synthèse vocale lit le français avec une prononciation étrangère. Conséquence : Les synthèses vocales risquent de lire le contenu avec une mauvaise prononciation.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran ; aussi la traduction automatique.
- **Où** : src/templates/confirmation.html, ligne 2

Extrait (secrets masqués) :

```html
<html>
```

**Comment corriger** :

1. Ajouter l'attribut lang sur la balise &lt;html&gt;.
2. Vérifier que chaque page l'a (gabarit commun).

Avant :

```html
<html>
```

Après :

```html
<html lang="fr">
```

- **Référence** : [WCAG 2.2 - 3.1.1 Langue de la page (RGAA 8.3, 8.4)](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

### A11Y-03 · Mineure · Accessibilité : Page sans titre

- **Problème** : Le document n'a pas de balise &lt;title&gt;.
- **Pourquoi c'est important** : Sans titre, la page ne peut pas être identifiée dans les onglets, l'historique ou par le lecteur d'écran. Conséquence : La page n'est pas identifiable dans les onglets, l'historique et par les lecteurs d'écran.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran, et tous ceux qui ouvrent plusieurs onglets.
- **Où** : src/templates/confirmation.html, ligne 3

Extrait (secrets masqués) :

```html
<head>
```

**Comment corriger** :

1. Ajouter une balise &lt;title&gt; dans &lt;head&gt;.
2. Y écrire le sujet de la page puis le nom du site.

Avant :

```html
<head>
  <title></title>
</head>
```

Après :

```html
<head>
  <title>Contact - Boulangerie Dupont</title>
</head>
```

- **Référence** : [WCAG 2.2 - 2.4.2 Titre de page (RGAA 8.5, 8.6)](https://www.w3.org/WAI/WCAG22/Understanding/page-titled.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

### GREEN-01 · Mineure · Green IT : Dépendance lourde connue

- **Problème** : Dépendance lodash complet (importé en bloc au lieu de fonctions unitaires), déclarée en version 4.17.11.
- **Pourquoi c'est important** : Une bibliothèque volumineuse alourdit le code envoyé à chaque utilisateur alors qu'une alternative légère existe. Conséquence : Le code de la dépendance alourdit le bundle livré à chaque utilisateur alors que des alternatives natives ou plus légères existent.
- **Qui est touché** : Tous les utilisateurs (temps de chargement) et l'équipe (maintenance).
- **Où** : package.json, ligne 17

Extrait (secrets masqués) :

```json
"lodash": "4.17.11",
```

**Comment corriger** :

1. Identifier les fonctions réellement utilisées.
2. Les remplacer par des API natives (Intl, fetch, querySelector) ou une bibliothèque légère.
3. Retirer la dépendance de package.json.

Avant :

```json
const moment = require("moment");
moment(d).format("DD/MM/YYYY");
```

Après :

```json
new Intl.DateTimeFormat("fr-FR").format(d);
```

- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Effort** : moyen
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

### GREEN-02 · Mineure · Green IT : Dépendance lourde connue

- **Problème** : Dépendance moment (bibliothèque de dates volumineuse, non modulaire), déclarée en version 2.24.0.
- **Pourquoi c'est important** : Une bibliothèque volumineuse alourdit le code envoyé à chaque utilisateur alors qu'une alternative légère existe. Conséquence : Le code de la dépendance alourdit le bundle livré à chaque utilisateur alors que des alternatives natives ou plus légères existent.
- **Qui est touché** : Tous les utilisateurs (temps de chargement) et l'équipe (maintenance).
- **Où** : package.json, ligne 18

Extrait (secrets masqués) :

```json
"moment": "2.24.0",
```

**Comment corriger** :

1. Identifier les fonctions réellement utilisées.
2. Les remplacer par des API natives (Intl, fetch, querySelector) ou une bibliothèque légère.
3. Retirer la dépendance de package.json.

Avant :

```json
const moment = require("moment");
moment(d).format("DD/MM/YYYY");
```

Après :

```json
new Intl.DateTimeFormat("fr-FR").format(d);
```

- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Effort** : moyen
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

## Problèmes suspectés (5)

### SEC-04 · Majeure · Sécurité : Requête SQL construite avec une variable

- **Problème** : Requête SQL assemblée par concaténation, template ou formatage avec une variable.
- **Pourquoi c'est important** : Un attaquant peut modifier la requête en tapant du SQL dans un champ : lire, modifier ou effacer la base. Conséquence : Une valeur contrôlée par l'utilisateur peut modifier la requête : lecture, modification ou suppression de données (injection SQL).
- **Qui est touché** : Tous les utilisateurs dont les données sont en base, et l'organisation.
- **Où** : src/routes/auth.js, ligne 29

Extrait (secrets masqués) :

```js
const sql = "SELECT * FROM utilisateurs WHERE email = '" + email + "' AND mot_de_passe = '" + hacher(motDePasse) + "'";
```

**Comment corriger** :

1. Remplacer la concaténation par une requête paramétrée (? ou $1).
2. Passer les valeurs dans un tableau séparé.
3. Tester avec une valeur contenant une apostrophe.

Avant :

```js
db.all("SELECT * FROM salles WHERE nom LIKE '%" + q + "%'")
```

Après :

```js
db.all("SELECT * FROM salles WHERE nom LIKE ?", ["%" + q + "%"])
```

Correction proposée pour ce constat (suggested_fix) :

```js
db.query("SELECT ... WHERE id = ?", [valeur]);
```

- **Référence** : [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- **Effort** : faible
- **Statut** : suspecté (sévérité majeure, confiance moyenne, détecté par python)

### SEC-05 · Majeure · Sécurité : Commande système construite avec une variable

- **Problème** : Commande système exécutée via un shell avec une valeur non littérale.
- **Pourquoi c'est important** : Une valeur externe passée au shell permet d'exécuter n'importe quelle commande sur le serveur. Conséquence : Une valeur externe interprétée par le shell permet d'exécuter des commandes arbitraires sur le serveur (injection de commande).
- **Qui est touché** : L'organisation (prise de contrôle du serveur) et tous les utilisateurs.
- **Où** : src/routes/export.js, ligne 24

Extrait (secrets masqués) :

```js
exec("cd " + DOSSIER + " && zip " + nom + ".zip " + nom + ".csv", function (err2) {
```

**Comment corriger** :

1. Remplacer exec par execFile avec une liste d'arguments.
2. Valider la valeur par liste blanche (lettres, chiffres, tirets).

Avant :

```js
exec("zip " + nom + ".zip " + nom + ".csv");
```

Après :

```js
execFile("zip", [nom + ".zip", nom + ".csv"]);
```

Correction proposée pour ce constat (suggested_fix) :

```js
execFile("commande", [argument], callback);
```

- **Référence** : [CWE-78](https://cwe.mitre.org/data/definitions/78.html)
- **Effort** : moyen
- **Statut** : suspecté (sévérité majeure, confiance moyenne, détecté par python)

### SEC-06 · Majeure · Sécurité : Requête SQL construite avec une variable

- **Problème** : Requête SQL assemblée par concaténation, template ou formatage avec une variable.
- **Pourquoi c'est important** : Un attaquant peut modifier la requête en tapant du SQL dans un champ : lire, modifier ou effacer la base. Conséquence : Une valeur contrôlée par l'utilisateur peut modifier la requête : lecture, modification ou suppression de données (injection SQL).
- **Qui est touché** : Tous les utilisateurs dont les données sont en base, et l'organisation.
- **Où** : src/routes/salles.js, ligne 14

Extrait (secrets masqués) :

```js
db.all("SELECT * FROM reservations WHERE salle_id = " + salle.id, function (err2, resas) {
```

**Comment corriger** :

1. Remplacer la concaténation par une requête paramétrée (? ou $1).
2. Passer les valeurs dans un tableau séparé.
3. Tester avec une valeur contenant une apostrophe.

Avant :

```js
db.all("SELECT * FROM salles WHERE nom LIKE '%" + q + "%'")
```

Après :

```js
db.all("SELECT * FROM salles WHERE nom LIKE ?", ["%" + q + "%"])
```

Correction proposée pour ce constat (suggested_fix) :

```js
db.query("SELECT ... WHERE id = ?", [valeur]);
```

- **Référence** : [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- **Effort** : faible
- **Statut** : suspecté (sévérité majeure, confiance moyenne, détecté par python)

### SEC-07 · Majeure · Sécurité : Requête SQL construite avec une variable

- **Problème** : Requête SQL assemblée par concaténation, template ou formatage avec une variable.
- **Pourquoi c'est important** : Un attaquant peut modifier la requête en tapant du SQL dans un champ : lire, modifier ou effacer la base. Conséquence : Une valeur contrôlée par l'utilisateur peut modifier la requête : lecture, modification ou suppression de données (injection SQL).
- **Qui est touché** : Tous les utilisateurs dont les données sont en base, et l'organisation.
- **Où** : src/routes/salles.js, ligne 25

Extrait (secrets masqués) :

```js
db.all("SELECT * FROM salles WHERE nom LIKE '%" + q + "%'", function (err, salles) {
```

**Comment corriger** :

1. Remplacer la concaténation par une requête paramétrée (? ou $1).
2. Passer les valeurs dans un tableau séparé.
3. Tester avec une valeur contenant une apostrophe.

Avant :

```js
db.all("SELECT * FROM salles WHERE nom LIKE '%" + q + "%'")
```

Après :

```js
db.all("SELECT * FROM salles WHERE nom LIKE ?", ["%" + q + "%"])
```

Correction proposée pour ce constat (suggested_fix) :

```js
db.query("SELECT ... WHERE id = ?", [valeur]);
```

- **Référence** : [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- **Effort** : faible
- **Statut** : suspecté (sévérité majeure, confiance moyenne, détecté par python)

### A11Y-04 · Mineure · Accessibilité : Lien sans texte explicite

- **Problème** : Le texte du lien ("cliquez ici") ne décrit pas sa destination hors contexte.
- **Pourquoi c'est important** : « Cliquez ici » ou un lien vide ne dit pas où il mène quand on le lit hors de son contexte. Conséquence : Dans la liste des liens d'un lecteur d'écran, ce lien est incompréhensible.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran (liste des liens) ou une synthèse vocale.
- **Où** : src/templates/confirmation.html, ligne 21

Extrait (secrets masqués) :

```html
<p>Pour suivre ou annuler votre demande, <a href="https://reservsalles.villebrune.example/mes-reservations">cliquez ici</a>.</p>
```

**Comment corriger** :

1. Réécrire le texte du lien pour qu'il décrive sa destination.
2. Pour un lien en icône, ajouter un aria-label explicite.

Avant :

```html
<a href="/tarifs">Cliquez ici</a>
```

Après :

```html
<a href="/tarifs">Voir nos tarifs</a>
```

- **Référence** : [WCAG 2.2 - 2.4.4 Fonction du lien (selon le contexte) (RGAA 6.1, 6.2)](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html)
- **Effort** : faible
- **Statut** : suspecté (sévérité mineure, confiance moyenne, détecté par python)

## Couverture par axe

| Axe | Statut | Fichiers analysés | Confirmés | Suspectés | Erreurs |
|---|---|---:|---:|---:|---:|
| Sécurité | analysé | 15 | 3 | 4 | 0 |
| Accessibilité | analysé | 1 | 3 | 1 | 0 |
| Green IT | analysé | 19 | 2 | 0 | 0 |

## Non-applicabilité

Les trois axes sont applicables à ce dépôt.

## Limites

### Sécurité

- Analyse statique par motifs (expressions régulières) : le flux de données n'est pas suivi d'un fichier à l'autre ; une variable non visible sur la ligne est signalée comme suspectée.
- Dépendances vulnérables (OSV), routes sans autorisation, accès aux ressources d'autrui (IDOR) et CSRF ne sont pas couverts par cette version de l'outil.
- XSS : seules les insertions HTML en JavaScript sont vérifiées (innerHTML, outerHTML, insertAdjacentHTML, document.write, dangerouslySetInnerHTML) ; les sorties de templates non échappées ne le sont pas.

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
