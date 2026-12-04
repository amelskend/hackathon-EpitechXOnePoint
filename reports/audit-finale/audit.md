# Rapport d'audit AuditAI : audit-finale

- **Dépôt audité** : audit-finale
- **Commit audité** : b2d17d7e7a46486c75c47cd8ca1350858c561af0
- **Date du rapport** : 2026-12-04T15:33:24+00:00
- **Modèle** : qwen3.5:4b (local, via Ollama)
- **Outils** : beautifulsoup4, llm, ollama qwen3.5:4b, python
- **Tableau de bord** : `dashboard.html` (même dossier)

Ce rapport est généré par le reporter Python à partir des seuls résultats validés et des catalogues `knowledge/` : le modèle ne rédige aucune partie du rapport.

## Résumé exécutif

1. État global : risque élevé (au moins un problème critique confirmé). 21 problème(s) détecté(s), dont 19 confirmé(s) : 3 critique(s), 7 majeur(s), 11 mineur(s) ; 3 axe(s) sur 3 analysé(s) sans erreur.
2. Risque n°1 : 1 × Fichier .env versionné contenant des secrets (Sécurité, critique). Le fichier .env contient les mots de passe de l'application : le publier revient à donner les clés.
3. Risque n°2 : 1 × Mot de passe haché avec un algorithme rapide ou un coût trop faible (Sécurité, critique). Si la base fuite, des mots de passe hachés trop rapidement sont retrouvés en quelques minutes.
4. Risque n°3 : 1 × Exécution dynamique de code (eval, exec, new Function) (Sécurité, critique). eval exécute du texte comme du code : si ce texte vient d'un utilisateur, il peut faire exécuter ce qu'il veut au serveur.
5. Première action : Révoquer et régénérer chaque secret du fichier. (concerne : .env).

## Synthèse

**19 problème(s) confirmé(s)** et **2 suspecté(s)**. **Niveau de risque : Élevé** (règle : Élevé si au moins un critique confirmé, Modéré si au moins un majeur confirmé, Faible si uniquement des mineurs confirmés). Chaque case donne : confirmés + suspectés.

| Sévérité | Sécurité | Accessibilité | Green IT | Total |
|---|---:|---:|---:|---:|
| Critique | 3 + 0 | 0 + 0 | 0 + 0 | 3 + 0 |
| Majeure | 1 + 1 | 4 + 0 | 1 + 0 | 6 + 1 |
| Mineure | 0 + 0 | 4 + 1 | 6 + 0 | 10 + 1 |

## Plan d'amélioration

Constats regroupés par règle. **Tout de suite** : critiques, et majeurs à effort faible ; **Cette semaine** : autres majeurs ; **Plus tard** : mineurs. Corriger une règle traite toutes ses occurrences.

| Tout de suite (10) | Cette semaine (0) | Plus tard (6) |
|---|---|---|
| 1 × Fichier .env versionné contenant des secrets (effort faible) |  | 2 × Lien sans texte explicite (effort faible) |
| 1 × Mot de passe haché avec un algorithme rapide ou un coût trop faible (effort moyen) |  | 1 × Langue de la page absente (effort faible) |
| 1 × Exécution dynamique de code (eval, exec, new Function) (effort moyen) |  | 1 × Dépendance lourde connue (effort moyen) |
| 4 × Image trop lourde (effort faible) |  | 1 × Police externe chargée par la page (effort faible) |
| 2 × Champ de formulaire sans étiquette ni instruction (effort faible) |  | 1 × Script externe chargé par la page (effort moyen) |
| 1 × Cookie sensible sans attribut Secure (effort faible) |  | 1 × Structure non restituée : saut de niveau de titre ou étiquette non associée (effort faible) |
| 1 × Contraste du texte insuffisant (effort faible) |  |  |
| 1 × Image sans alternative textuelle (effort faible) |  |  |
| 1 × Composant sans nom accessible ou sans rôle (effort faible) |  |  |
| 1 × Requête SQL construite avec une variable (effort faible) |  |  |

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

- **Où** : routes/compte.js
- **Pourquoi** : Si la base fuite, des mots de passe hachés trop rapidement sont retrouvés en quelques minutes.
- **Effort** : moyen · **Référence** : [CWE-916](https://cwe.mitre.org/data/definitions/916.html)
- **Constats** : SEC-02 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Hacher avec bcrypt (coût 12) ou Argon2id.
  2. Re-hacher chaque mot de passe à la prochaine connexion réussie.
  3. Ne plus utiliser MD5 ou SHA seuls pour un mot de passe.

#### 1 × Exécution dynamique de code (eval, exec, new Function) (Sécurité, critique)

- **Où** : routes/trajets.js
- **Pourquoi** : eval exécute du texte comme du code : si ce texte vient d'un utilisateur, il peut faire exécuter ce qu'il veut au serveur.
- **Effort** : moyen · **Référence** : [CWE-95](https://cwe.mitre.org/data/definitions/95.html)
- **Constats** : SEC-03 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Supprimer eval et new Function.
  2. Utiliser JSON.parse pour lire des données, ou une table des opérations autorisées.

#### 4 × Image trop lourde (Green IT, majeure)

- **Où** : public/img/campus.png, public/img/avatars/membre-1.png, public/img/avatars/membre-2.png, public/img/avatars/membre-3.png
- **Pourquoi** : Une image trop lourde ralentit la page et consomme des données et de l'énergie à chaque visite.
- **Effort** : faible · **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Constats** : GREEN-01, GREEN-03, GREEN-04, GREEN-05 (4 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Redimensionner l'image à sa taille d'affichage réelle.
  2. La convertir en WebP ou AVIF et la compresser.
  3. Ajouter loading="lazy" si elle est hors du premier écran.

#### 2 × Champ de formulaire sans étiquette ni instruction (Accessibilité, majeure)

- **Où** : views/index.ejs (2)
- **Pourquoi** : Sans étiquette, on ne sait pas quoi saisir dans le champ, ni s'il est obligatoire.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Constats** : A11Y-02, A11Y-05 (2 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Ajouter un &lt;label&gt; visible relié au champ (for = id).
  2. Indiquer les champs obligatoires avec required ou aria-required="true".
  3. Garder le placeholder seulement comme exemple de saisie.

#### 1 × Cookie sensible sans attribut Secure (Sécurité, majeure)

- **Où** : server.js
- **Pourquoi** : Sans Secure, le cookie de session peut circuler en clair et être intercepté (wifi public).
- **Effort** : faible · **Référence** : [CWE-614](https://cwe.mitre.org/data/definitions/614.html)
- **Constats** : SEC-04 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Ajouter secure: true au cookie de session en production.
  2. Derrière un proxy, ajouter app.set("trust proxy", 1).

#### 1 × Contraste du texte insuffisant (Accessibilité, majeure)

- **Où** : public/css/style.css
- **Pourquoi** : Un texte trop pâle sur son fond est difficile, voire impossible, à lire.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 1.4.3 Contraste minimum (RGAA 3.2)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- **Constats** : A11Y-01 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Mesurer le contraste texte/fond : 4,5:1 minimum (3:1 pour le grand texte).
  2. Foncer la couleur du texte ou éclaircir le fond.
  3. Vérifier à nouveau avec un outil de contraste.

#### 1 × Image sans alternative textuelle (Accessibilité, majeure)

- **Où** : views/index.ejs
- **Pourquoi** : Une personne aveugle n'entend rien à la place de l'image : l'information qu'elle porte est perdue.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Constats** : A11Y-03 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Repérer chaque image signalée.
  2. Ajouter un attribut alt qui dit ce que l'image apporte (pas « image de… »).
  3. Mettre alt="" si l'image est purement décorative.

#### 1 × Composant sans nom accessible ou sans rôle (Accessibilité, majeure)

- **Où** : views/trajet.ejs
- **Pourquoi** : Un bouton sans nom (ou avec un simple symbole) est annoncé « bouton », sans dire à quoi il sert.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 4.1.2 Nom, rôle et valeur (RGAA 7.1, 11.9)](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html)
- **Constats** : A11Y-04 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Donner un nom à l'élément : texte visible ou aria-label.
  2. Utiliser un élément natif &lt;button&gt; plutôt qu'un &lt;div&gt; cliquable.
  3. Donner un attribut title à chaque iframe.

#### 1 × Requête SQL construite avec une variable (Sécurité, majeure)

- **Où** : routes/trajets.js
- **Pourquoi** : Un attaquant peut modifier la requête en tapant du SQL dans un champ : lire, modifier ou effacer la base.
- **Effort** : faible · **Référence** : [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- **Constats** : SEC-05 (0 confirmé(s), 1 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Remplacer la concaténation par une requête paramétrée (? ou $1).
  2. Passer les valeurs dans un tableau séparé.
  3. Tester avec une valeur contenant une apostrophe.

### Plus tard (problèmes mineurs)

#### 2 × Lien sans texte explicite (Accessibilité, mineure)

- **Où** : views/partials/entete.ejs (2)
- **Pourquoi** : « Cliquez ici » ou un lien vide ne dit pas où il mène quand on le lit hors de son contexte.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 2.4.4 Fonction du lien (selon le contexte) (RGAA 6.1, 6.2)](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html)
- **Constats** : A11Y-07, A11Y-08 (2 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Réécrire le texte du lien pour qu'il décrive sa destination.
  2. Pour un lien en icône, ajouter un aria-label explicite.

#### 1 × Langue de la page absente (Accessibilité, mineure)

- **Où** : views/partials/entete.ejs
- **Pourquoi** : Sans langue déclarée, la synthèse vocale lit le français avec une prononciation étrangère.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 3.1.1 Langue de la page (RGAA 8.3, 8.4)](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
- **Constats** : A11Y-06 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Ajouter l'attribut lang sur la balise &lt;html&gt;.
  2. Vérifier que chaque page l'a (gabarit commun).

#### 1 × Dépendance lourde connue (Green IT, mineure)

- **Où** : package.json
- **Pourquoi** : Une bibliothèque volumineuse alourdit le code envoyé à chaque utilisateur alors qu'une alternative légère existe.
- **Effort** : moyen · **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Constats** : GREEN-02 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Identifier les fonctions réellement utilisées.
  2. Les remplacer par des API natives (Intl, fetch, querySelector) ou une bibliothèque légère.
  3. Retirer la dépendance de package.json.

#### 1 × Police externe chargée par la page (Green IT, mineure)

- **Où** : views/partials/entete.ejs
- **Pourquoi** : Une police chargée depuis un autre site ajoute des requêtes et retarde l'affichage du texte.
- **Effort** : faible · **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Constats** : GREEN-06 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Préférer une police système (system-ui).
  2. Sinon, héberger une seule police en WOFF2, limitée aux graisses utilisées.

#### 1 × Script externe chargé par la page (Green IT, mineure)

- **Où** : views/partials/entete.ejs
- **Pourquoi** : Un script tiers est téléchargé et exécuté à chaque visite, même s'il sert peu.
- **Effort** : moyen · **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Constats** : GREEN-07 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Vérifier si le script est vraiment nécessaire ; sinon le supprimer.
  2. Sinon, l'héberger localement en version minifiée, chargé avec defer.

#### 1 × Structure non restituée : saut de niveau de titre ou étiquette non associée (Accessibilité, mineure)

- **Où** : views/index.ejs
- **Pourquoi** : Les lecteurs d'écran s'appuient sur les titres et les étiquettes pour parcourir la page : une structure incohérente désoriente.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 1.3.1 Information et relations (RGAA 9.1, 11.1)](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html)
- **Constats** : A11Y-09 (0 confirmé(s), 1 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Respecter l'ordre des niveaux de titre (h1, puis h2, puis h3).
  2. Relier chaque label à son champ avec for et id identiques.

## Problèmes confirmés (19)

### SEC-01 · Critique · Sécurité : Fichier .env versionné contenant des secrets

- **Problème** : Fichier .env listé par git ls-files, avec 1 valeur(s) sensible(s) : SESSION\_SECRET.
- **Pourquoi c'est important** : Le fichier .env contient les mots de passe de l'application : le publier revient à donner les clés. Conséquence : Les secrets de configuration sont publiés avec le code et restent dans l'historique git.
- **Qui est touché** : L'organisation (accès à ses services, coûts), et les utilisateurs dont les données sont protégées par ce secret.
- **Où** : .env, ligne 2

Extrait (secrets masqués) :

```
SESSION_SECRET=covo****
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
# .env.example (versionné, sans valeur)
JWT_SECRET=
```

- **Référence** : [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité critique, confiance haute, détecté par python)

### SEC-02 · Critique · Sécurité : Mot de passe haché avec un algorithme rapide ou un coût trop faible

- **Problème** : Mot de passe haché avec SHA1, algorithme rapide sans coût de calcul (sur la ligne même).
- **Pourquoi c'est important** : Si la base fuite, des mots de passe hachés trop rapidement sont retrouvés en quelques minutes. Conséquence : En cas de fuite de la base, les mots de passe sont retrouvés en quelques minutes par force brute ou tables précalculées.
- **Qui est touché** : Tous les utilisateurs inscrits, et leurs autres comptes s'ils réutilisent le même mot de passe.
- **Où** : routes/compte.js, ligne 8

Extrait (secrets masqués) :

```js
return crypto.createHash("sha1").update(mdp).digest("hex");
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

### SEC-03 · Critique · Sécurité : Exécution dynamique de code (eval, exec, new Function)

- **Problème** : Appel à eval sur une valeur non littérale issue de l'entrée utilisateur.
- **Pourquoi c'est important** : eval exécute du texte comme du code : si ce texte vient d'un utilisateur, il peut faire exécuter ce qu'il veut au serveur. Conséquence : Si la chaîne évaluée contient une donnée externe, un attaquant peut exécuter du code arbitraire sur le serveur ou dans le navigateur.
- **Qui est touché** : L'organisation (prise de contrôle du serveur) et tous les utilisateurs.
- **Où** : routes/trajets.js, ligne 23

Extrait (secrets masqués) :

```js
liste = lignes.filter(function (trajet) { return eval(req.query.filtre); });
```

**Comment corriger** :

1. Supprimer eval et new Function.
2. Utiliser JSON.parse pour lire des données, ou une table des opérations autorisées.

Avant :

```js
const filtre = eval(req.query.filtre);
```

Après :

```js
const filtre = JSON.parse(req.query.filtre);
```

- **Référence** : [CWE-95](https://cwe.mitre.org/data/definitions/95.html)
- **Effort** : moyen
- **Statut** : confirmé (sévérité critique, confiance haute, détecté par python)

### SEC-04 · Majeure · Sécurité : Cookie sensible sans attribut Secure

- **Problème** : Option secure explicitement désactivée sur un cookie.
- **Pourquoi c'est important** : Sans Secure, le cookie de session peut circuler en clair et être intercepté (wifi public). Conséquence : Le cookie de session peut être envoyé en HTTP non chiffré et intercepté sur le réseau.
- **Qui est touché** : Les utilisateurs connectés.
- **Où** : server.js, ligne 17

Extrait (secrets masqués) :

```js
cookie: { secure: false, httpOnly: false },
```

**Comment corriger** :

1. Ajouter secure: true au cookie de session en production.
2. Derrière un proxy, ajouter app.set("trust proxy", 1).

Avant :

```js
app.use(session({ resave: false, saveUninitialized: false }));
```

Après :

```js
app.use(session({ resave: false, saveUninitialized: false,
  cookie: { secure: true, httpOnly: true, sameSite: "lax" } }));
```

Correction proposée pour ce constat (suggested_fix) :

```js
cookie: { httpOnly: true, secure: true, sameSite: "lax" }
```

- **Référence** : [CWE-614](https://cwe.mitre.org/data/definitions/614.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité majeure, confiance moyenne, détecté par python)

### A11Y-01 · Majeure · Accessibilité : Contraste du texte insuffisant

- **Problème** : Règle « .bouton » : texte #fff sur fond #8bc34a, contraste calculé 2.10:1, inférieur au seuil de 4.5:1.
- **Pourquoi c'est important** : Un texte trop pâle sur son fond est difficile, voire impossible, à lire. Conséquence : Le texte est difficile à lire pour les personnes malvoyantes ou en plein soleil.
- **Qui est touché** : Personnes malvoyantes, seniors, et tout le monde sur mobile en plein soleil.
- **Où** : public/css/style.css, lignes 65–70

Extrait (secrets masqués) :

```css
.bouton {
  display: inline-block;
  padding: 0.6rem 1.2rem;
  background: #8bc34a;
  color: #fff;
  text-decoration: none;
```

**Comment corriger** :

1. Mesurer le contraste texte/fond : 4,5:1 minimum (3:1 pour le grand texte).
2. Foncer la couleur du texte ou éclaircir le fond.
3. Vérifier à nouveau avec un outil de contraste.

Avant :

```css
.note { color: #999999; background: #ffffff; }
```

Après :

```css
.note { color: #595959; background: #ffffff; }
```

Correction proposée pour ce constat (suggested_fix) :

```css
.bouton {
  display: inline-block;
  padding: 0.6rem 1.2rem;
  background: #8bc34a;
  color: #000;
  text-decoration: none;
}
```

- **Référence** : [WCAG 2.2 - 1.4.3 Contraste minimum (RGAA 3.2)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité majeure, confiance haute, détecté par python, llm)

### A11Y-02 · Majeure · Accessibilité : Champ de formulaire sans étiquette ni instruction

- **Problème** : Le champ &lt;select&gt; n'a ni &lt;label&gt;, ni aria-label, ni aria-labelledby, ni title.
- **Pourquoi c'est important** : Sans étiquette, on ne sait pas quoi saisir dans le champ, ni s'il est obligatoire. Conséquence : Une personne utilisant un lecteur d'écran ne sait pas quoi saisir dans ce champ.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran, personnes avec des troubles cognitifs, et tout le monde quand le placeholder disparaît à la saisie.
- **Où** : views/index.ejs, ligne 10

Extrait (secrets masqués) :

```html
<select name="filtre">
```

**Comment corriger** :

1. Ajouter un &lt;label&gt; visible relié au champ (for = id).
2. Indiquer les champs obligatoires avec required ou aria-required="true".
3. Garder le placeholder seulement comme exemple de saisie.

Avant :

```html
<input type="email" placeholder="E-mail">
```

Après :

```html
<label for="email">E-mail</label>
<input id="email" type="email" required>
```

Correction proposée pour ce constat (suggested_fix) :

```html
<select name="filtre" id="filtre">
      <option value="">Tous les trajets</option>
      <option value="trajet.prix <= 3">3 € ou moins</option>
      <option value="trajet.places >= 2">Au moins 2 places</option>
    </select>
    <label for="filtre">Filtre de recherche</label>
```

- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité majeure, confiance haute, détecté par python, llm)

### A11Y-03 · Majeure · Accessibilité : Image sans alternative textuelle

- **Problème** : La balise &lt;img&gt; n'a pas d'attribut alt : un lecteur d'écran ne peut pas restituer son contenu.
- **Pourquoi c'est important** : Une personne aveugle n'entend rien à la place de l'image : l'information qu'elle porte est perdue. Conséquence : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Qui est touché** : Personnes aveugles ou malvoyantes qui utilisent un lecteur d'écran.
- **Où** : views/index.ejs, ligne 25

Extrait (secrets masqués) :

```html
<img src="/public/img/avatars/<%= t.avatar %>" class="avatar">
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

Correction proposée pour ce constat (suggested_fix) :

```html
<img src="/public/img/avatars/<%= t.avatar %>" class="avatar" alt="Photo de <%= t.prenom %>">
```

- **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité majeure, confiance haute, détecté par python, llm)

### A11Y-04 · Majeure · Accessibilité : Composant sans nom accessible ou sans rôle

- **Problème** : L'iframe n'a pas d'attribut title.
- **Pourquoi c'est important** : Un bouton sans nom (ou avec un simple symbole) est annoncé « bouton », sans dire à quoi il sert. Conséquence : Une personne utilisant un lecteur d'écran ne sait pas ce que contient le cadre.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran ou la commande vocale.
- **Où** : views/trajet.ejs, ligne 16

Extrait (secrets masqués) :

```html
<iframe src="https://www.openstreetmap.org/export/embed.html?bbox=-1.66,48.10,-1.62,48.13" width="100%" height="300"></iframe>
```

**Comment corriger** :

1. Donner un nom à l'élément : texte visible ou aria-label.
2. Utiliser un élément natif &lt;button&gt; plutôt qu'un &lt;div&gt; cliquable.
3. Donner un attribut title à chaque iframe.

Avant :

```html
<div class="burger" onclick="menu()">☰</div>
```

Après :

```html
<button type="button" aria-label="Ouvrir le menu" onclick="menu()">☰</button>
```

- **Référence** : [WCAG 2.2 - 4.1.2 Nom, rôle et valeur (RGAA 7.1, 11.9)](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité majeure, confiance haute, détecté par python)

### GREEN-01 · Majeure · Green IT : Image trop lourde

- **Problème** : Image de 3.3 Mo (3408485 octets), au-delà du seuil de 500 Ko.
- **Pourquoi c'est important** : Une image trop lourde ralentit la page et consomme des données et de l'énergie à chaque visite. Conséquence : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Qui est touché** : Tous les visiteurs, surtout sur mobile ou avec une connexion lente ; et l'empreinte environnementale du service.
- **Où** : public/img/campus.png (fichier entier)

Extrait (secrets masqués) :

```
Taille mesurée : 3.3 Mo (3408485 octets), 1700 x 900 px
```

**Comment corriger** :

1. Redimensionner l'image à sa taille d'affichage réelle.
2. La convertir en WebP ou AVIF et la compresser.
3. Ajouter loading="lazy" si elle est hors du premier écran.

Avant :

```
<img src="img/devanture.png">  <!-- 3,8 Mo, 1600 px -->
```

Après :

```
<img src="img/devanture-800.webp" width="800" height="550" loading="lazy" alt="…">
```

- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Effort** : faible
- **Statut** : confirmé (sévérité majeure, confiance haute, détecté par python)

### A11Y-05 · Mineure · Accessibilité : Champ de formulaire sans étiquette ni instruction

- **Problème** : Le champ &lt;input&gt; n'est décrit que par son placeholder.
- **Pourquoi c'est important** : Sans étiquette, on ne sait pas quoi saisir dans le champ, ni s'il est obligatoire. Conséquence : Le placeholder disparaît pendant la saisie et n'est pas toujours restitué comme une étiquette.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran, personnes avec des troubles cognitifs, et tout le monde quand le placeholder disparaît à la saisie.
- **Où** : views/index.ejs, ligne 9

Extrait (secrets masqués) :

```html
<input type="text" name="ville" value="<%= ville %>" placeholder="Ville de départ">
```

**Comment corriger** :

1. Ajouter un &lt;label&gt; visible relié au champ (for = id).
2. Indiquer les champs obligatoires avec required ou aria-required="true".
3. Garder le placeholder seulement comme exemple de saisie.

Avant :

```html
<input type="email" placeholder="E-mail">
```

Après :

```html
<label for="email">E-mail</label>
<input id="email" type="email" required>
```

Correction proposée pour ce constat (suggested_fix) :

```html
<label for="ville">Ville de départ</label><input type="text" name="ville" id="ville" value="<%= ville %>" placeholder="Ville de départ">
```

- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python, llm)

### A11Y-06 · Mineure · Accessibilité : Langue de la page absente

- **Problème** : La balise &lt;html&gt; n'indique pas la langue de la page (attribut lang absent ou vide).
- **Pourquoi c'est important** : Sans langue déclarée, la synthèse vocale lit le français avec une prononciation étrangère. Conséquence : Les synthèses vocales risquent de lire le contenu avec une mauvaise prononciation.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran ; aussi la traduction automatique.
- **Où** : views/partials/entete.ejs, ligne 2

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

### A11Y-07 · Mineure · Accessibilité : Lien sans texte explicite

- **Problème** : Le lien n'a aucun intitulé (ni texte, ni aria-label, ni image avec alt).
- **Pourquoi c'est important** : « Cliquez ici » ou un lien vide ne dit pas où il mène quand on le lit hors de son contexte. Conséquence : Un lecteur d'écran annonce seulement « lien », sans indiquer sa destination.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran (liste des liens) ou une synthèse vocale.
- **Où** : views/partials/entete.ejs, ligne 16

Extrait (secrets masqués) :

```html
<a href="/"><i class="fa-solid fa-car"></i></a>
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
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

### A11Y-08 · Mineure · Accessibilité : Lien sans texte explicite

- **Problème** : Le lien n'a aucun intitulé (ni texte, ni aria-label, ni image avec alt).
- **Pourquoi c'est important** : « Cliquez ici » ou un lien vide ne dit pas où il mène quand on le lit hors de son contexte. Conséquence : Un lecteur d'écran annonce seulement « lien », sans indiquer sa destination.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran (liste des liens) ou une synthèse vocale.
- **Où** : views/partials/entete.ejs, ligne 17

Extrait (secrets masqués) :

```html
<a href="/compte"><i class="fa-solid fa-user"></i></a>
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
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

### GREEN-02 · Mineure · Green IT : Dépendance lourde connue

- **Problème** : Dépendance moment (bibliothèque de dates volumineuse, non modulaire), déclarée en version 2.29.3.
- **Pourquoi c'est important** : Une bibliothèque volumineuse alourdit le code envoyé à chaque utilisateur alors qu'une alternative légère existe. Conséquence : Le code de la dépendance alourdit le bundle livré à chaque utilisateur alors que des alternatives natives ou plus légères existent.
- **Qui est touché** : Tous les utilisateurs (temps de chargement) et l'équipe (maintenance).
- **Où** : package.json, ligne 15

Extrait (secrets masqués) :

```json
"moment": "2.29.3",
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

### GREEN-03 · Mineure · Green IT : Image trop lourde

- **Problème** : Image de 1.1 Mo (1104901 octets), au-delà du seuil de 500 Ko.
- **Pourquoi c'est important** : Une image trop lourde ralentit la page et consomme des données et de l'énergie à chaque visite. Conséquence : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Qui est touché** : Tous les visiteurs, surtout sur mobile ou avec une connexion lente ; et l'empreinte environnementale du service.
- **Où** : public/img/avatars/membre-1.png (fichier entier)

Extrait (secrets masqués) :

```
Taille mesurée : 1.1 Mo (1104901 octets), 700 x 700 px
```

**Comment corriger** :

1. Redimensionner l'image à sa taille d'affichage réelle.
2. La convertir en WebP ou AVIF et la compresser.
3. Ajouter loading="lazy" si elle est hors du premier écran.

Avant :

```
<img src="img/devanture.png">  <!-- 3,8 Mo, 1600 px -->
```

Après :

```
<img src="img/devanture-800.webp" width="800" height="550" loading="lazy" alt="…">
```

- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Effort** : faible
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

### GREEN-04 · Mineure · Green IT : Image trop lourde

- **Problème** : Image de 1.2 Mo (1278621 octets), au-delà du seuil de 500 Ko.
- **Pourquoi c'est important** : Une image trop lourde ralentit la page et consomme des données et de l'énergie à chaque visite. Conséquence : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Qui est touché** : Tous les visiteurs, surtout sur mobile ou avec une connexion lente ; et l'empreinte environnementale du service.
- **Où** : public/img/avatars/membre-2.png (fichier entier)

Extrait (secrets masqués) :

```
Taille mesurée : 1.2 Mo (1278621 octets), 700 x 700 px
```

**Comment corriger** :

1. Redimensionner l'image à sa taille d'affichage réelle.
2. La convertir en WebP ou AVIF et la compresser.
3. Ajouter loading="lazy" si elle est hors du premier écran.

Avant :

```
<img src="img/devanture.png">  <!-- 3,8 Mo, 1600 px -->
```

Après :

```
<img src="img/devanture-800.webp" width="800" height="550" loading="lazy" alt="…">
```

- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Effort** : faible
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

### GREEN-05 · Mineure · Green IT : Image trop lourde

- **Problème** : Image de 840 Ko (860522 octets), au-delà du seuil de 500 Ko.
- **Pourquoi c'est important** : Une image trop lourde ralentit la page et consomme des données et de l'énergie à chaque visite. Conséquence : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Qui est touché** : Tous les visiteurs, surtout sur mobile ou avec une connexion lente ; et l'empreinte environnementale du service.
- **Où** : public/img/avatars/membre-3.png (fichier entier)

Extrait (secrets masqués) :

```
Taille mesurée : 840 Ko (860522 octets), 700 x 700 px
```

**Comment corriger** :

1. Redimensionner l'image à sa taille d'affichage réelle.
2. La convertir en WebP ou AVIF et la compresser.
3. Ajouter loading="lazy" si elle est hors du premier écran.

Avant :

```
<img src="img/devanture.png">  <!-- 3,8 Mo, 1600 px -->
```

Après :

```
<img src="img/devanture-800.webp" width="800" height="550" loading="lazy" alt="…">
```

- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Effort** : faible
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

### GREEN-06 · Mineure · Green IT : Police externe chargée par la page

- **Problème** : Police chargée depuis un domaine externe : https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.css
- **Pourquoi c'est important** : Une police chargée depuis un autre site ajoute des requêtes et retarde l'affichage du texte. Conséquence : Requêtes supplémentaires vers un tiers à chaque visite, poids des fichiers de police et affichage retardé du texte.
- **Qui est touché** : Tous les visiteurs, et leur vie privée (le fournisseur voit chaque visite).
- **Où** : views/partials/entete.ejs, ligne 8

Extrait (secrets masqués) :

```html
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.css">
```

**Comment corriger** :

1. Préférer une police système (system-ui).
2. Sinon, héberger une seule police en WOFF2, limitée aux graisses utilisées.

Avant :

```html
<link href="https://fonts.googleapis.com/css2?family=Roboto" rel="stylesheet">
```

Après :

```html
body { font-family: system-ui, -apple-system, "Segoe UI", sans-serif; }
```

- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Effort** : faible
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

### GREEN-07 · Mineure · Green IT : Script externe chargé par la page

- **Problème** : Script chargé depuis un domaine externe : https://unpkg.com/leaflet@1.9.4/dist/leaflet.js
- **Pourquoi c'est important** : Un script tiers est téléchargé et exécuté à chaque visite, même s'il sert peu. Conséquence : Requête et exécution d'un script tiers à chaque visite : poids transféré, temps CPU et dépendance à un domaine externe.
- **Qui est touché** : Tous les visiteurs (poids, temps de calcul), et la sécurité si le fournisseur est compromis.
- **Où** : views/partials/entete.ejs, ligne 10

Extrait (secrets masqués) :

```html
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
```

**Comment corriger** :

1. Vérifier si le script est vraiment nécessaire ; sinon le supprimer.
2. Sinon, l'héberger localement en version minifiée, chargé avec defer.

Avant :

```html
<script src="https://code.jquery.com/jquery-3.7.1.js"></script>
```

Après :

```html
<script src="/js/app.min.js" defer></script>
```

- **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Effort** : moyen
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

## Problèmes suspectés (2)

### SEC-05 · Majeure · Sécurité : Requête SQL construite avec une variable

- **Problème** : Requête SQL assemblée par concaténation, template ou formatage avec une variable.
- **Pourquoi c'est important** : Un attaquant peut modifier la requête en tapant du SQL dans un champ : lire, modifier ou effacer la base. Conséquence : Une valeur contrôlée par l'utilisateur peut modifier la requête : lecture, modification ou suppression de données (injection SQL).
- **Qui est touché** : Tous les utilisateurs dont les données sont en base, et l'organisation.
- **Où** : routes/trajets.js, ligne 17

Extrait (secrets masqués) :

```js
const sql = "SELECT t.*, m.prenom, m.telephone, m.email, m.avatar FROM trajets t JOIN membres m ON m.id = t.conducteur_id " +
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

### A11Y-09 · Mineure · Accessibilité : Structure non restituée : saut de niveau de titre ou étiquette non associée

- **Problème** : Saut de niveau de titre : &lt;h1&gt; (ligne 5) suivi de &lt;h3&gt;.
- **Pourquoi c'est important** : Les lecteurs d'écran s'appuient sur les titres et les étiquettes pour parcourir la page : une structure incohérente désoriente. Conséquence : La navigation par titres d'un lecteur d'écran donne une structure incohérente.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran ou la navigation par titres.
- **Où** : views/index.ejs, ligne 27

Extrait (secrets masqués) :

```html
<h3><%= t.depart %> → <%= t.arrivee %></h3>
```

**Comment corriger** :

1. Respecter l'ordre des niveaux de titre (h1, puis h2, puis h3).
2. Relier chaque label à son champ avec for et id identiques.

Avant :

```html
<h1>Accueil</h1>
<h4>Bienvenue</h4>
```

Après :

```html
<h1>Accueil</h1>
<h2>Bienvenue</h2>
```

Correction proposée pour ce constat (suggested_fix) :

```html
<h2><%= t.depart %> → <%= t.arrivee %></h2>
```

- **Référence** : [WCAG 2.2 - 1.3.1 Information et relations (RGAA 9.1, 11.1)](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html)
- **Effort** : faible
- **Statut** : suspecté (sévérité mineure, confiance moyenne, détecté par python, llm)

## Couverture par axe

| Axe | Statut | Fichiers analysés | Confirmés | Suspectés | Erreurs |
|---|---|---:|---:|---:|---:|
| Sécurité | analysé | 11 | 4 | 1 | 0 |
| Accessibilité | analysé | 5 | 8 | 1 | 0 |
| Green IT | analysé | 20 | 7 | 0 | 0 |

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
