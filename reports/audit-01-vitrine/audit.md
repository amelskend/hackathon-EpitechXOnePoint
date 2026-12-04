# Rapport d'audit AuditAI : audit-01-vitrine

- **Dépôt audité** : audit-01-vitrine
- **Commit audité** : a56095fa67224949543b76de28c0deceb7744206
- **Date du rapport** : 2026-12-04T14:58:37+00:00
- **Modèle** : qwen3.5:4b, non sollicité pendant cet audit (option --llm absente) (local, via Ollama)
- **Outils** : beautifulsoup4, python
- **Tableau de bord** : `dashboard.html` (même dossier)

Ce rapport est généré par le reporter Python à partir des seuls résultats validés et des catalogues `knowledge/` : le modèle ne rédige aucune partie du rapport.

## Résumé exécutif

1. État global : risque élevé (au moins un problème critique confirmé). 51 problème(s) détecté(s), dont 44 confirmé(s) : 3 critique(s), 16 majeur(s), 32 mineur(s) ; 3 axe(s) sur 3 analysé(s) sans erreur.
2. Risque n°1 : 3 × Secret écrit en clair dans le dépôt (Sécurité, critique). Toute personne qui voit le code peut utiliser ce mot de passe ou cette clé à la place de l'application.
3. Risque n°2 : 5 × Image sans alternative textuelle (Accessibilité, majeure). Une personne aveugle n'entend rien à la place de l'image : l'information qu'elle porte est perdue.
4. Risque n°3 : 5 × Image trop lourde (Green IT, majeure). Une image trop lourde ralentit la page et consomme des données et de l'énergie à chaque visite.
5. Première action : Révoquer la clé ou changer le mot de passe tout de suite (il reste dans l'historique git). (concerne : js/config.js (2), contact.html).

## Synthèse

**44 problème(s) confirmé(s)** et **7 suspecté(s)**. **Niveau de risque : Élevé** (règle : Élevé si au moins un critique confirmé, Modéré si au moins un majeur confirmé, Faible si uniquement des mineurs confirmés). Chaque case donne : confirmés + suspectés.

| Sévérité | Sécurité | Accessibilité | Green IT | Total |
|---|---:|---:|---:|---:|
| Critique | 3 + 0 | 0 + 0 | 0 + 0 | 3 + 0 |
| Majeure | 0 + 0 | 12 + 0 | 4 + 0 | 16 + 0 |
| Mineure | 0 + 0 | 10 + 7 | 15 + 0 | 25 + 7 |

## Plan d'amélioration

Constats regroupés par règle. **Tout de suite** : critiques, et majeurs à effort faible ; **Cette semaine** : autres majeurs ; **Plus tard** : mineurs. Corriger une règle traite toutes ses occurrences.

| Tout de suite (5) | Cette semaine (0) | Plus tard (7) |
|---|---|---|
| 3 × Secret écrit en clair dans le dépôt (effort faible) |  | 10 × Champ de formulaire sans étiquette ni instruction (effort faible) |
| 5 × Image sans alternative textuelle (effort faible) |  | 6 × Script externe chargé par la page (effort moyen) |
| 5 × Image trop lourde (effort faible) |  | 5 × Police externe chargée par la page (effort faible) |
| 4 × Composant sans nom accessible ou sans rôle (effort faible) |  | 3 × Dépendance lourde connue (effort moyen) |
| 3 × Fonctionnalité non utilisable au clavier (effort faible) |  | 2 × Structure non restituée : saut de niveau de titre ou étiquette non associée (effort faible) |
|  |  | 4 × Lien sans texte explicite (effort faible) |
|  |  | 1 × Langue de la page absente (effort faible) |

### Tout de suite (problèmes critiques, et majeurs à effort faible)

#### 3 × Secret écrit en clair dans le dépôt (Sécurité, critique)

- **Où** : js/config.js (2), contact.html
- **Pourquoi** : Toute personne qui voit le code peut utiliser ce mot de passe ou cette clé à la place de l'application.
- **Effort** : faible · **Référence** : [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **Constats** : SEC-01, SEC-02, SEC-03 (3 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Révoquer la clé ou changer le mot de passe tout de suite (il reste dans l'historique git).
  2. Lire la valeur depuis une variable d'environnement.
  3. Ajouter un scanner de secrets (Gitleaks) avant chaque commit.

#### 5 × Image sans alternative textuelle (Accessibilité, majeure)

- **Où** : galerie.html (4), index.html
- **Pourquoi** : Une personne aveugle n'entend rien à la place de l'image : l'information qu'elle porte est perdue.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Constats** : A11Y-02, A11Y-03, A11Y-04, A11Y-05, A11Y-06 (5 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Repérer chaque image signalée.
  2. Ajouter un attribut alt qui dit ce que l'image apporte (pas « image de… »).
  3. Mettre alt="" si l'image est purement décorative.

#### 5 × Image trop lourde (Green IT, majeure)

- **Où** : img/galerie-1.png, img/galerie-2.png, img/galerie-3.png, img/galerie-4.png et 1 autre(s) fichier(s)
- **Pourquoi** : Une image trop lourde ralentit la page et consomme des données et de l'énergie à chaque visite.
- **Effort** : faible · **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Constats** : GREEN-01, GREEN-02, GREEN-03, GREEN-04, GREEN-07 (5 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Redimensionner l'image à sa taille d'affichage réelle.
  2. La convertir en WebP ou AVIF et la compresser.
  3. Ajouter loading="lazy" si elle est hors du premier écran.

#### 4 × Composant sans nom accessible ou sans rôle (Accessibilité, majeure)

- **Où** : index.html (3), contact.html
- **Pourquoi** : Un bouton sans nom (ou avec un simple symbole) est annoncé « bouton », sans dire à quoi il sert.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 4.1.2 Nom, rôle et valeur (RGAA 7.1, 11.9)](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html)
- **Constats** : A11Y-01, A11Y-07, A11Y-09, A11Y-11 (4 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Donner un nom à l'élément : texte visible ou aria-label.
  2. Utiliser un élément natif &lt;button&gt; plutôt qu'un &lt;div&gt; cliquable.
  3. Donner un attribut title à chaque iframe.

#### 3 × Fonctionnalité non utilisable au clavier (Accessibilité, majeure)

- **Où** : index.html (3)
- **Pourquoi** : Une fonction utilisable seulement à la souris est inaccessible à qui navigue au clavier.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 2.1.1 Clavier (RGAA 7.3)](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html)
- **Constats** : A11Y-08, A11Y-10, A11Y-12 (3 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Remplacer l'élément cliquable par un &lt;button&gt; ou un &lt;a href&gt; natif.
  2. À défaut, ajouter tabindex="0", un rôle et la gestion des touches Entrée et Espace.
  3. Tester la page avec la seule touche Tab.

### Plus tard (problèmes mineurs)

#### 10 × Champ de formulaire sans étiquette ni instruction (Accessibilité, mineure)

- **Où** : inscription.html (10)
- **Pourquoi** : Sans étiquette, on ne sait pas quoi saisir dans le champ, ni s'il est obligatoire.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Constats** : A11Y-17, A11Y-18, A11Y-19, A11Y-20, A11Y-21, A11Y-22, A11Y-26, A11Y-27, A11Y-28, A11Y-29 (6 confirmé(s), 4 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Ajouter un &lt;label&gt; visible relié au champ (for = id).
  2. Indiquer les champs obligatoires avec required ou aria-required="true".
  3. Garder le placeholder seulement comme exemple de saisie.

#### 6 × Script externe chargé par la page (Green IT, mineure)

- **Où** : index.html (4), inscription.html (2)
- **Pourquoi** : Un script tiers est téléchargé et exécuté à chaque visite, même s'il sert peu.
- **Effort** : moyen · **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Constats** : GREEN-10, GREEN-11, GREEN-12, GREEN-13, GREEN-15, GREEN-16 (6 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Vérifier si le script est vraiment nécessaire ; sinon le supprimer.
  2. Sinon, l'héberger localement en version minifiée, chargé avec defer.

#### 5 × Police externe chargée par la page (Green IT, mineure)

- **Où** : index.html (2), contact.html, galerie.html, inscription.html
- **Pourquoi** : Une police chargée depuis un autre site ajoute des requêtes et retarde l'affichage du texte.
- **Effort** : faible · **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Constats** : GREEN-05, GREEN-06, GREEN-08, GREEN-09, GREEN-14 (5 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Préférer une police système (system-ui).
  2. Sinon, héberger une seule police en WOFF2, limitée aux graisses utilisées.

#### 3 × Dépendance lourde connue (Green IT, mineure)

- **Où** : package.json (3)
- **Pourquoi** : Une bibliothèque volumineuse alourdit le code envoyé à chaque utilisateur alors qu'une alternative légère existe.
- **Effort** : moyen · **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Constats** : GREEN-17, GREEN-18, GREEN-19 (3 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Identifier les fonctions réellement utilisées.
  2. Les remplacer par des API natives (Intl, fetch, querySelector) ou une bibliothèque légère.
  3. Retirer la dépendance de package.json.

#### 2 × Structure non restituée : saut de niveau de titre ou étiquette non associée (Accessibilité, mineure)

- **Où** : index.html (2)
- **Pourquoi** : Les lecteurs d'écran s'appuient sur les titres et les étiquettes pour parcourir la page : une structure incohérente désoriente.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 1.3.1 Information et relations (RGAA 9.1, 11.1)](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html)
- **Constats** : A11Y-15, A11Y-16 (2 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Respecter l'ordre des niveaux de titre (h1, puis h2, puis h3).
  2. Relier chaque label à son champ avec for et id identiques.

#### 4 × Lien sans texte explicite (Accessibilité, mineure)

- **Où** : index.html (4)
- **Pourquoi** : « Cliquez ici » ou un lien vide ne dit pas où il mène quand on le lit hors de son contexte.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 2.4.4 Fonction du lien (selon le contexte) (RGAA 6.1, 6.2)](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html)
- **Constats** : A11Y-14, A11Y-23, A11Y-24, A11Y-25 (1 confirmé(s), 3 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Réécrire le texte du lien pour qu'il décrive sa destination.
  2. Pour un lien en icône, ajouter un aria-label explicite.

#### 1 × Langue de la page absente (Accessibilité, mineure)

- **Où** : index.html
- **Pourquoi** : Sans langue déclarée, la synthèse vocale lit le français avec une prononciation étrangère.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 3.1.1 Langue de la page (RGAA 8.3, 8.4)](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
- **Constats** : A11Y-13 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Ajouter l'attribut lang sur la balise &lt;html&gt;.
  2. Vérifier que chaque page l'a (gabarit commun).

## Problèmes confirmés (44)

### SEC-01 · Critique · Sécurité : Secret écrit en clair dans le dépôt

- **Problème** : Jeton au format reconnaissable (fournisseur connu) écrit en clair.
- **Pourquoi c'est important** : Toute personne qui voit le code peut utiliser ce mot de passe ou cette clé à la place de l'application. Conséquence : Toute personne ayant accès au dépôt (ou à son historique git) peut réutiliser ce secret pour accéder au service ou à la base de données concernés.
- **Qui est touché** : L'organisation (accès à ses services, coûts), et les utilisateurs dont les données sont protégées par ce secret.
- **Où** : contact.html, ligne 33

Extrait (secrets masqués) :

```html
src="https://www.google.com/maps/embed/v1/place?key=AIza****&q=Montreuil"
```

**Comment corriger** :

1. Révoquer la clé ou changer le mot de passe tout de suite (il reste dans l'historique git).
2. Lire la valeur depuis une variable d'environnement.
3. Ajouter un scanner de secrets (Gitleaks) avant chaque commit.

Avant :

```html
const API_KEY = "AIza****";
```

Après :

```html
const API_KEY = proc****;
```

- **Référence** : [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité critique, confiance haute, détecté par python)

### SEC-02 · Critique · Sécurité : Secret écrit en clair dans le dépôt

- **Problème** : Jeton au format reconnaissable (fournisseur connu) écrit en clair.
- **Pourquoi c'est important** : Toute personne qui voit le code peut utiliser ce mot de passe ou cette clé à la place de l'application. Conséquence : Toute personne ayant accès au dépôt (ou à son historique git) peut réutiliser ce secret pour accéder au service ou à la base de données concernés.
- **Qui est touché** : L'organisation (accès à ses services, coûts), et les utilisateurs dont les données sont protégées par ce secret.
- **Où** : js/config.js, ligne 4

Extrait (secrets masqués) :

```js
googleMapsKey: "AIza****",
```

**Comment corriger** :

1. Révoquer la clé ou changer le mot de passe tout de suite (il reste dans l'historique git).
2. Lire la valeur depuis une variable d'environnement.
3. Ajouter un scanner de secrets (Gitleaks) avant chaque commit.

Avant :

```js
const API_KEY = "AIza****";
```

Après :

```js
const API_KEY = proc****;
```

- **Référence** : [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité critique, confiance haute, détecté par python)

### SEC-03 · Critique · Sécurité : Secret écrit en clair dans le dépôt

- **Problème** : Valeur littérale affectée à « brevoApiKey », nom désignant un secret.
- **Pourquoi c'est important** : Toute personne qui voit le code peut utiliser ce mot de passe ou cette clé à la place de l'application. Conséquence : Toute personne ayant accès au dépôt (ou à son historique git) peut réutiliser ce secret pour accéder au service ou à la base de données concernés.
- **Qui est touché** : L'organisation (accès à ses services, coûts), et les utilisateurs dont les données sont protégées par ce secret.
- **Où** : js/config.js, ligne 5

Extrait (secrets masqués) :

```js
brevoApiKey: "xkey****",
```

**Comment corriger** :

1. Révoquer la clé ou changer le mot de passe tout de suite (il reste dans l'historique git).
2. Lire la valeur depuis une variable d'environnement.
3. Ajouter un scanner de secrets (Gitleaks) avant chaque commit.

Avant :

```js
const API_KEY = "AIza****";
```

Après :

```js
const API_KEY = proc****;
```

- **Référence** : [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité critique, confiance moyenne, détecté par python)

### A11Y-01 · Majeure · Accessibilité : Composant sans nom accessible ou sans rôle

- **Problème** : L'iframe n'a pas d'attribut title.
- **Pourquoi c'est important** : Un bouton sans nom (ou avec un simple symbole) est annoncé « bouton », sans dire à quoi il sert. Conséquence : Une personne utilisant un lecteur d'écran ne sait pas ce que contient le cadre.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran ou la commande vocale.
- **Où** : contact.html, ligne 32

Extrait (secrets masqués) :

```html
<iframe class="carte"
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

### A11Y-02 · Majeure · Accessibilité : Image sans alternative textuelle

- **Problème** : La balise &lt;img&gt; n'a pas d'attribut alt : un lecteur d'écran ne peut pas restituer son contenu.
- **Pourquoi c'est important** : Une personne aveugle n'entend rien à la place de l'image : l'information qu'elle porte est perdue. Conséquence : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Qui est touché** : Personnes aveugles ou malvoyantes qui utilisent un lecteur d'écran.
- **Où** : galerie.html, ligne 28

Extrait (secrets masqués) :

```html
<img src="img/galerie-1.png">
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

### A11Y-03 · Majeure · Accessibilité : Image sans alternative textuelle

- **Problème** : La balise &lt;img&gt; n'a pas d'attribut alt : un lecteur d'écran ne peut pas restituer son contenu.
- **Pourquoi c'est important** : Une personne aveugle n'entend rien à la place de l'image : l'information qu'elle porte est perdue. Conséquence : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Qui est touché** : Personnes aveugles ou malvoyantes qui utilisent un lecteur d'écran.
- **Où** : galerie.html, ligne 29

Extrait (secrets masqués) :

```html
<img src="img/galerie-2.png">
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

### A11Y-04 · Majeure · Accessibilité : Image sans alternative textuelle

- **Problème** : La balise &lt;img&gt; n'a pas d'attribut alt : un lecteur d'écran ne peut pas restituer son contenu.
- **Pourquoi c'est important** : Une personne aveugle n'entend rien à la place de l'image : l'information qu'elle porte est perdue. Conséquence : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Qui est touché** : Personnes aveugles ou malvoyantes qui utilisent un lecteur d'écran.
- **Où** : galerie.html, ligne 30

Extrait (secrets masqués) :

```html
<img src="img/galerie-3.png">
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

### A11Y-05 · Majeure · Accessibilité : Image sans alternative textuelle

- **Problème** : La balise &lt;img&gt; n'a pas d'attribut alt : un lecteur d'écran ne peut pas restituer son contenu.
- **Pourquoi c'est important** : Une personne aveugle n'entend rien à la place de l'image : l'information qu'elle porte est perdue. Conséquence : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Qui est touché** : Personnes aveugles ou malvoyantes qui utilisent un lecteur d'écran.
- **Où** : galerie.html, ligne 31

Extrait (secrets masqués) :

```html
<img src="img/galerie-4.png">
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

### A11Y-06 · Majeure · Accessibilité : Image sans alternative textuelle

- **Problème** : La balise &lt;img&gt; n'a pas d'attribut alt : un lecteur d'écran ne peut pas restituer son contenu.
- **Pourquoi c'est important** : Une personne aveugle n'entend rien à la place de l'image : l'information qu'elle porte est perdue. Conséquence : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Qui est touché** : Personnes aveugles ou malvoyantes qui utilisent un lecteur d'écran.
- **Où** : index.html, ligne 18

Extrait (secrets masqués) :

```html
<a href="index.html"><img src="img/logo.png" class="logo"></a>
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

### A11Y-07 · Majeure · Accessibilité : Composant sans nom accessible ou sans rôle

- **Problème** : Nom accessible non explicite : le seul texte de &lt;div&gt; est « ☰ », sans aria-label.
- **Pourquoi c'est important** : Un bouton sans nom (ou avec un simple symbole) est annoncé « bouton », sans dire à quoi il sert. Conséquence : Un lecteur d'écran annonce le nom du symbole (ou rien), sans dire à quoi sert l'élément.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran ou la commande vocale.
- **Où** : index.html, ligne 19

Extrait (secrets masqués) :

```html
<div class="burger" onclick="basculerMenu()">☰</div>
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

### A11Y-08 · Majeure · Accessibilité : Fonctionnalité non utilisable au clavier

- **Problème** : L'élément &lt;div&gt; réagit au clic (onclick) mais ne peut pas recevoir le focus clavier (pas de tabindex).
- **Pourquoi c'est important** : Une fonction utilisable seulement à la souris est inaccessible à qui navigue au clavier. Conséquence : La fonctionnalité est inaccessible aux personnes qui naviguent au clavier.
- **Qui est touché** : Personnes qui ne peuvent pas utiliser de souris (handicap moteur, lecteur d'écran).
- **Où** : index.html, ligne 19

Extrait (secrets masqués) :

```html
<div class="burger" onclick="basculerMenu()">☰</div>
```

**Comment corriger** :

1. Remplacer l'élément cliquable par un &lt;button&gt; ou un &lt;a href&gt; natif.
2. À défaut, ajouter tabindex="0", un rôle et la gestion des touches Entrée et Espace.
3. Tester la page avec la seule touche Tab.

Avant :

```html
<div onclick="commander()">Commander</div>
```

Après :

```html
<button type="button" onclick="commander()">Commander</button>
```

- **Référence** : [WCAG 2.2 - 2.1.1 Clavier (RGAA 7.3)](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité majeure, confiance haute, détecté par python)

### A11Y-09 · Majeure · Accessibilité : Composant sans nom accessible ou sans rôle

- **Problème** : Nom accessible non explicite : le seul texte de &lt;div&gt; est « ‹ », sans aria-label.
- **Pourquoi c'est important** : Un bouton sans nom (ou avec un simple symbole) est annoncé « bouton », sans dire à quoi il sert. Conséquence : Un lecteur d'écran annonce le nom du symbole (ou rien), sans dire à quoi sert l'élément.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran ou la commande vocale.
- **Où** : index.html, ligne 50

Extrait (secrets masqués) :

```html
<div class="fleche gauche" onclick="carrouselPrecedent()">‹</div>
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

### A11Y-10 · Majeure · Accessibilité : Fonctionnalité non utilisable au clavier

- **Problème** : L'élément &lt;div&gt; réagit au clic (onclick) mais ne peut pas recevoir le focus clavier (pas de tabindex).
- **Pourquoi c'est important** : Une fonction utilisable seulement à la souris est inaccessible à qui navigue au clavier. Conséquence : La fonctionnalité est inaccessible aux personnes qui naviguent au clavier.
- **Qui est touché** : Personnes qui ne peuvent pas utiliser de souris (handicap moteur, lecteur d'écran).
- **Où** : index.html, ligne 50

Extrait (secrets masqués) :

```html
<div class="fleche gauche" onclick="carrouselPrecedent()">‹</div>
```

**Comment corriger** :

1. Remplacer l'élément cliquable par un &lt;button&gt; ou un &lt;a href&gt; natif.
2. À défaut, ajouter tabindex="0", un rôle et la gestion des touches Entrée et Espace.
3. Tester la page avec la seule touche Tab.

Avant :

```html
<div onclick="commander()">Commander</div>
```

Après :

```html
<button type="button" onclick="commander()">Commander</button>
```

- **Référence** : [WCAG 2.2 - 2.1.1 Clavier (RGAA 7.3)](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité majeure, confiance haute, détecté par python)

### A11Y-11 · Majeure · Accessibilité : Composant sans nom accessible ou sans rôle

- **Problème** : Nom accessible non explicite : le seul texte de &lt;div&gt; est « › », sans aria-label.
- **Pourquoi c'est important** : Un bouton sans nom (ou avec un simple symbole) est annoncé « bouton », sans dire à quoi il sert. Conséquence : Un lecteur d'écran annonce le nom du symbole (ou rien), sans dire à quoi sert l'élément.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran ou la commande vocale.
- **Où** : index.html, ligne 52

Extrait (secrets masqués) :

```html
<div class="fleche droite" onclick="carrouselSuivant()">›</div>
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

### A11Y-12 · Majeure · Accessibilité : Fonctionnalité non utilisable au clavier

- **Problème** : L'élément &lt;div&gt; réagit au clic (onclick) mais ne peut pas recevoir le focus clavier (pas de tabindex).
- **Pourquoi c'est important** : Une fonction utilisable seulement à la souris est inaccessible à qui navigue au clavier. Conséquence : La fonctionnalité est inaccessible aux personnes qui naviguent au clavier.
- **Qui est touché** : Personnes qui ne peuvent pas utiliser de souris (handicap moteur, lecteur d'écran).
- **Où** : index.html, ligne 52

Extrait (secrets masqués) :

```html
<div class="fleche droite" onclick="carrouselSuivant()">›</div>
```

**Comment corriger** :

1. Remplacer l'élément cliquable par un &lt;button&gt; ou un &lt;a href&gt; natif.
2. À défaut, ajouter tabindex="0", un rôle et la gestion des touches Entrée et Espace.
3. Tester la page avec la seule touche Tab.

Avant :

```html
<div onclick="commander()">Commander</div>
```

Après :

```html
<button type="button" onclick="commander()">Commander</button>
```

- **Référence** : [WCAG 2.2 - 2.1.1 Clavier (RGAA 7.3)](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité majeure, confiance haute, détecté par python)

### GREEN-01 · Majeure · Green IT : Image trop lourde

- **Problème** : Image de 2.1 Mo (2207249 octets), au-delà du seuil de 500 Ko.
- **Pourquoi c'est important** : Une image trop lourde ralentit la page et consomme des données et de l'énergie à chaque visite. Conséquence : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Qui est touché** : Tous les visiteurs, surtout sur mobile ou avec une connexion lente ; et l'empreinte environnementale du service.
- **Où** : img/galerie-1.png (fichier entier)

Extrait (secrets masqués) :

```
Taille mesurée : 2.1 Mo (2207249 octets), 1200 x 900 px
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

### GREEN-02 · Majeure · Green IT : Image trop lourde

- **Problème** : Image de 2.8 Mo (2914882 octets), au-delà du seuil de 500 Ko.
- **Pourquoi c'est important** : Une image trop lourde ralentit la page et consomme des données et de l'énergie à chaque visite. Conséquence : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Qui est touché** : Tous les visiteurs, surtout sur mobile ou avec une connexion lente ; et l'empreinte environnementale du service.
- **Où** : img/galerie-2.png (fichier entier)

Extrait (secrets masqués) :

```
Taille mesurée : 2.8 Mo (2914882 octets), 1200 x 900 px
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

### GREEN-03 · Majeure · Green IT : Image trop lourde

- **Problème** : Image de 2.8 Mo (2913345 octets), au-delà du seuil de 500 Ko.
- **Pourquoi c'est important** : Une image trop lourde ralentit la page et consomme des données et de l'énergie à chaque visite. Conséquence : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Qui est touché** : Tous les visiteurs, surtout sur mobile ou avec une connexion lente ; et l'empreinte environnementale du service.
- **Où** : img/galerie-3.png (fichier entier)

Extrait (secrets masqués) :

```
Taille mesurée : 2.8 Mo (2913345 octets), 1200 x 900 px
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

### GREEN-04 · Majeure · Green IT : Image trop lourde

- **Problème** : Image de 2.4 Mo (2544253 octets), au-delà du seuil de 500 Ko.
- **Pourquoi c'est important** : Une image trop lourde ralentit la page et consomme des données et de l'énergie à chaque visite. Conséquence : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Qui est touché** : Tous les visiteurs, surtout sur mobile ou avec une connexion lente ; et l'empreinte environnementale du service.
- **Où** : img/galerie-4.png (fichier entier)

Extrait (secrets masqués) :

```
Taille mesurée : 2.4 Mo (2544253 octets), 1200 x 900 px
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

### A11Y-13 · Mineure · Accessibilité : Langue de la page absente

- **Problème** : La balise &lt;html&gt; n'indique pas la langue de la page (attribut lang absent ou vide).
- **Pourquoi c'est important** : Sans langue déclarée, la synthèse vocale lit le français avec une prononciation étrangère. Conséquence : Les synthèses vocales risquent de lire le contenu avec une mauvaise prononciation.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran ; aussi la traduction automatique.
- **Où** : index.html, ligne 2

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

### A11Y-14 · Mineure · Accessibilité : Lien sans texte explicite

- **Problème** : Le lien n'a aucun intitulé (ni texte, ni aria-label, ni image avec alt).
- **Pourquoi c'est important** : « Cliquez ici » ou un lien vide ne dit pas où il mène quand on le lit hors de son contexte. Conséquence : Un lecteur d'écran annonce seulement « lien », sans indiquer sa destination.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran (liste des liens) ou une synthèse vocale.
- **Où** : index.html, ligne 18

Extrait (secrets masqués) :

```html
<a href="index.html"><img src="img/logo.png" class="logo"></a>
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

### A11Y-15 · Mineure · Accessibilité : Structure non restituée : saut de niveau de titre ou étiquette non associée

- **Problème** : Saut de niveau de titre : &lt;h1&gt; (ligne 40) suivi de &lt;h3&gt;.
- **Pourquoi c'est important** : Les lecteurs d'écran s'appuient sur les titres et les étiquettes pour parcourir la page : une structure incohérente désoriente. Conséquence : La navigation par titres d'un lecteur d'écran donne une structure incohérente.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran ou la navigation par titres.
- **Où** : index.html, ligne 57

Extrait (secrets masqués) :

```html
<h3>Prochains matchs</h3>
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

- **Référence** : [WCAG 2.2 - 1.3.1 Information et relations (RGAA 9.1, 11.1)](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

### A11Y-16 · Mineure · Accessibilité : Structure non restituée : saut de niveau de titre ou étiquette non associée

- **Problème** : Saut de niveau de titre : &lt;h3&gt; (ligne 71) suivi de &lt;h5&gt;.
- **Pourquoi c'est important** : Les lecteurs d'écran s'appuient sur les titres et les étiquettes pour parcourir la page : une structure incohérente désoriente. Conséquence : La navigation par titres d'un lecteur d'écran donne une structure incohérente.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran ou la navigation par titres.
- **Où** : index.html, ligne 74

Extrait (secrets masqués) :

```html
<h5>Basket</h5>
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

- **Référence** : [WCAG 2.2 - 1.3.1 Information et relations (RGAA 9.1, 11.1)](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

### A11Y-17 · Mineure · Accessibilité : Champ de formulaire sans étiquette ni instruction

- **Problème** : Le champ &lt;input&gt; n'est décrit que par son placeholder.
- **Pourquoi c'est important** : Sans étiquette, on ne sait pas quoi saisir dans le champ, ni s'il est obligatoire. Conséquence : Le placeholder disparaît pendant la saisie et n'est pas toujours restitué comme une étiquette.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran, personnes avec des troubles cognitifs, et tout le monde quand le placeholder disparaît à la saisie.
- **Où** : inscription.html, ligne 33

Extrait (secrets masqués) :

```html
<input type="text" name="nom" placeholder="Nom" class="obligatoire">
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

- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

### A11Y-18 · Mineure · Accessibilité : Champ de formulaire sans étiquette ni instruction

- **Problème** : Le champ &lt;input&gt; n'est décrit que par son placeholder.
- **Pourquoi c'est important** : Sans étiquette, on ne sait pas quoi saisir dans le champ, ni s'il est obligatoire. Conséquence : Le placeholder disparaît pendant la saisie et n'est pas toujours restitué comme une étiquette.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran, personnes avec des troubles cognitifs, et tout le monde quand le placeholder disparaît à la saisie.
- **Où** : inscription.html, ligne 34

Extrait (secrets masqués) :

```html
<input type="text" name="prenom" placeholder="Prénom" class="obligatoire">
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

- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

### A11Y-19 · Mineure · Accessibilité : Champ de formulaire sans étiquette ni instruction

- **Problème** : Le champ &lt;input&gt; n'est décrit que par son placeholder.
- **Pourquoi c'est important** : Sans étiquette, on ne sait pas quoi saisir dans le champ, ni s'il est obligatoire. Conséquence : Le placeholder disparaît pendant la saisie et n'est pas toujours restitué comme une étiquette.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran, personnes avec des troubles cognitifs, et tout le monde quand le placeholder disparaît à la saisie.
- **Où** : inscription.html, ligne 35

Extrait (secrets masqués) :

```html
<input type="text" name="naissance" placeholder="Date de naissance (JJ/MM/AAAA)" class="obligatoire">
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

- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

### A11Y-20 · Mineure · Accessibilité : Champ de formulaire sans étiquette ni instruction

- **Problème** : Le champ &lt;input&gt; n'est décrit que par son placeholder.
- **Pourquoi c'est important** : Sans étiquette, on ne sait pas quoi saisir dans le champ, ni s'il est obligatoire. Conséquence : Le placeholder disparaît pendant la saisie et n'est pas toujours restitué comme une étiquette.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran, personnes avec des troubles cognitifs, et tout le monde quand le placeholder disparaît à la saisie.
- **Où** : inscription.html, ligne 47

Extrait (secrets masqués) :

```html
<input type="email" name="email" placeholder="E-mail" class="obligatoire">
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

- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

### A11Y-21 · Mineure · Accessibilité : Champ de formulaire sans étiquette ni instruction

- **Problème** : Le champ &lt;input&gt; n'est décrit que par son placeholder.
- **Pourquoi c'est important** : Sans étiquette, on ne sait pas quoi saisir dans le champ, ni s'il est obligatoire. Conséquence : Le placeholder disparaît pendant la saisie et n'est pas toujours restitué comme une étiquette.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran, personnes avec des troubles cognitifs, et tout le monde quand le placeholder disparaît à la saisie.
- **Où** : inscription.html, ligne 48

Extrait (secrets masqués) :

```html
<input type="tel" name="telephone" placeholder="Téléphone">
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

- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

### A11Y-22 · Mineure · Accessibilité : Champ de formulaire sans étiquette ni instruction

- **Problème** : Le champ &lt;input&gt; n'est décrit que par son placeholder.
- **Pourquoi c'est important** : Sans étiquette, on ne sait pas quoi saisir dans le champ, ni s'il est obligatoire. Conséquence : Le placeholder disparaît pendant la saisie et n'est pas toujours restitué comme une étiquette.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran, personnes avec des troubles cognitifs, et tout le monde quand le placeholder disparaît à la saisie.
- **Où** : inscription.html, ligne 49

Extrait (secrets masqués) :

```html
<input type="text" name="adresse" placeholder="Adresse postale">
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

- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité mineure, confiance haute, détecté par python)

### GREEN-05 · Mineure · Green IT : Police externe chargée par la page

- **Problème** : Police chargée depuis un domaine externe : https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&amp;family=Open+Sans:wght@300..800&amp;family=Bebas+Neue&amp;family=Pacifico&amp;display=swap
- **Pourquoi c'est important** : Une police chargée depuis un autre site ajoute des requêtes et retarde l'affichage du texte. Conséquence : Requêtes supplémentaires vers un tiers à chaque visite, poids des fichiers de police et affichage retardé du texte.
- **Qui est touché** : Tous les visiteurs, et leur vie privée (le fournisseur voit chaque visite).
- **Où** : contact.html, ligne 7

Extrait (secrets masqués) :

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&display=swap">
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

### GREEN-06 · Mineure · Green IT : Police externe chargée par la page

- **Problème** : Police chargée depuis un domaine externe : https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&amp;family=Open+Sans:wght@300..800&amp;family=Bebas+Neue&amp;family=Pacifico&amp;display=swap
- **Pourquoi c'est important** : Une police chargée depuis un autre site ajoute des requêtes et retarde l'affichage du texte. Conséquence : Requêtes supplémentaires vers un tiers à chaque visite, poids des fichiers de police et affichage retardé du texte.
- **Qui est touché** : Tous les visiteurs, et leur vie privée (le fournisseur voit chaque visite).
- **Où** : galerie.html, ligne 7

Extrait (secrets masqués) :

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&display=swap">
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

### GREEN-07 · Mineure · Green IT : Image trop lourde

- **Problème** : Image de 858 Ko (878462 octets), au-delà du seuil de 500 Ko.
- **Pourquoi c'est important** : Une image trop lourde ralentit la page et consomme des données et de l'énergie à chaque visite. Conséquence : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Qui est touché** : Tous les visiteurs, surtout sur mobile ou avec une connexion lente ; et l'empreinte environnementale du service.
- **Où** : img/logo.png (fichier entier)

Extrait (secrets masqués) :

```
Taille mesurée : 858 Ko (878462 octets), 800 x 800 px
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

### GREEN-08 · Mineure · Green IT : Police externe chargée par la page

- **Problème** : Police chargée depuis un domaine externe : https://fonts.googleapis.com
- **Pourquoi c'est important** : Une police chargée depuis un autre site ajoute des requêtes et retarde l'affichage du texte. Conséquence : Requêtes supplémentaires vers un tiers à chaque visite, poids des fichiers de police et affichage retardé du texte.
- **Qui est touché** : Tous les visiteurs, et leur vie privée (le fournisseur voit chaque visite).
- **Où** : index.html, ligne 7

Extrait (secrets masqués) :

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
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

### GREEN-09 · Mineure · Green IT : Police externe chargée par la page

- **Problème** : Police chargée depuis un domaine externe : https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&amp;family=Open+Sans:wght@300..800&amp;family=Bebas+Neue&amp;family=Pacifico&amp;display=swap
- **Pourquoi c'est important** : Une police chargée depuis un autre site ajoute des requêtes et retarde l'affichage du texte. Conséquence : Requêtes supplémentaires vers un tiers à chaque visite, poids des fichiers de police et affichage retardé du texte.
- **Qui est touché** : Tous les visiteurs, et leur vie privée (le fournisseur voit chaque visite).
- **Où** : index.html, ligne 8

Extrait (secrets masqués) :

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&display=swap">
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

### GREEN-10 · Mineure · Green IT : Script externe chargé par la page

- **Problème** : Script chargé depuis un domaine externe : https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js
- **Pourquoi c'est important** : Un script tiers est téléchargé et exécuté à chaque visite, même s'il sert peu. Conséquence : Requête et exécution d'un script tiers à chaque visite : poids transféré, temps CPU et dépendance à un domaine externe.
- **Qui est touché** : Tous les visiteurs (poids, temps de calcul), et la sécurité si le fournisseur est compromis.
- **Où** : index.html, ligne 11

Extrait (secrets masqués) :

```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js"></script>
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

### GREEN-11 · Mineure · Green IT : Script externe chargé par la page

- **Problème** : Script chargé depuis un domaine externe : https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/js/bootstrap.js
- **Pourquoi c'est important** : Un script tiers est téléchargé et exécuté à chaque visite, même s'il sert peu. Conséquence : Requête et exécution d'un script tiers à chaque visite : poids transféré, temps CPU et dépendance à un domaine externe.
- **Qui est touché** : Tous les visiteurs (poids, temps de calcul), et la sécurité si le fournisseur est compromis.
- **Où** : index.html, ligne 12

Extrait (secrets masqués) :

```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/js/bootstrap.js"></script>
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

### GREEN-12 · Mineure · Green IT : Script externe chargé par la page

- **Problème** : Script chargé depuis un domaine externe : https://cdnjs.cloudflare.com/ajax/libs/lodash.js/4.17.15/lodash.js
- **Pourquoi c'est important** : Un script tiers est téléchargé et exécuté à chaque visite, même s'il sert peu. Conséquence : Requête et exécution d'un script tiers à chaque visite : poids transféré, temps CPU et dépendance à un domaine externe.
- **Qui est touché** : Tous les visiteurs (poids, temps de calcul), et la sécurité si le fournisseur est compromis.
- **Où** : index.html, ligne 13

Extrait (secrets masqués) :

```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/lodash.js/4.17.15/lodash.js"></script>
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

### GREEN-13 · Mineure · Green IT : Script externe chargé par la page

- **Problème** : Script chargé depuis un domaine externe : https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js
- **Pourquoi c'est important** : Un script tiers est téléchargé et exécuté à chaque visite, même s'il sert peu. Conséquence : Requête et exécution d'un script tiers à chaque visite : poids transféré, temps CPU et dépendance à un domaine externe.
- **Qui est touché** : Tous les visiteurs (poids, temps de calcul), et la sécurité si le fournisseur est compromis.
- **Où** : index.html, ligne 14

Extrait (secrets masqués) :

```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js"></script>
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

### GREEN-14 · Mineure · Green IT : Police externe chargée par la page

- **Problème** : Police chargée depuis un domaine externe : https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&amp;family=Open+Sans:wght@300..800&amp;family=Bebas+Neue&amp;family=Pacifico&amp;display=swap
- **Pourquoi c'est important** : Une police chargée depuis un autre site ajoute des requêtes et retarde l'affichage du texte. Conséquence : Requêtes supplémentaires vers un tiers à chaque visite, poids des fichiers de police et affichage retardé du texte.
- **Qui est touché** : Tous les visiteurs, et leur vie privée (le fournisseur voit chaque visite).
- **Où** : inscription.html, ligne 7

Extrait (secrets masqués) :

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&display=swap">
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

### GREEN-15 · Mineure · Green IT : Script externe chargé par la page

- **Problème** : Script chargé depuis un domaine externe : https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js
- **Pourquoi c'est important** : Un script tiers est téléchargé et exécuté à chaque visite, même s'il sert peu. Conséquence : Requête et exécution d'un script tiers à chaque visite : poids transféré, temps CPU et dépendance à un domaine externe.
- **Qui est touché** : Tous les visiteurs (poids, temps de calcul), et la sécurité si le fournisseur est compromis.
- **Où** : inscription.html, ligne 10

Extrait (secrets masqués) :

```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js"></script>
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

### GREEN-16 · Mineure · Green IT : Script externe chargé par la page

- **Problème** : Script chargé depuis un domaine externe : https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js
- **Pourquoi c'est important** : Un script tiers est téléchargé et exécuté à chaque visite, même s'il sert peu. Conséquence : Requête et exécution d'un script tiers à chaque visite : poids transféré, temps CPU et dépendance à un domaine externe.
- **Qui est touché** : Tous les visiteurs (poids, temps de calcul), et la sécurité si le fournisseur est compromis.
- **Où** : inscription.html, ligne 11

Extrait (secrets masqués) :

```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js"></script>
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

### GREEN-17 · Mineure · Green IT : Dépendance lourde connue

- **Problème** : Dépendance jquery (remplaçable par les API DOM natives), déclarée en version 3.4.1.
- **Pourquoi c'est important** : Une bibliothèque volumineuse alourdit le code envoyé à chaque utilisateur alors qu'une alternative légère existe. Conséquence : Le code de la dépendance alourdit le bundle livré à chaque utilisateur alors que des alternatives natives ou plus légères existent.
- **Qui est touché** : Tous les utilisateurs (temps de chargement) et l'équipe (maintenance).
- **Où** : package.json, ligne 10

Extrait (secrets masqués) :

```json
"jquery": "3.4.1",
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

### GREEN-18 · Mineure · Green IT : Dépendance lourde connue

- **Problème** : Dépendance lodash complet (importé en bloc au lieu de fonctions unitaires), déclarée en version 4.17.15.
- **Pourquoi c'est important** : Une bibliothèque volumineuse alourdit le code envoyé à chaque utilisateur alors qu'une alternative légère existe. Conséquence : Le code de la dépendance alourdit le bundle livré à chaque utilisateur alors que des alternatives natives ou plus légères existent.
- **Qui est touché** : Tous les utilisateurs (temps de chargement) et l'équipe (maintenance).
- **Où** : package.json, ligne 11

Extrait (secrets masqués) :

```json
"lodash": "4.17.15",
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

### GREEN-19 · Mineure · Green IT : Dépendance lourde connue

- **Problème** : Dépendance moment (bibliothèque de dates volumineuse, non modulaire), déclarée en version 2.29.1.
- **Pourquoi c'est important** : Une bibliothèque volumineuse alourdit le code envoyé à chaque utilisateur alors qu'une alternative légère existe. Conséquence : Le code de la dépendance alourdit le bundle livré à chaque utilisateur alors que des alternatives natives ou plus légères existent.
- **Qui est touché** : Tous les utilisateurs (temps de chargement) et l'équipe (maintenance).
- **Où** : package.json, ligne 12

Extrait (secrets masqués) :

```json
"moment": "2.29.1"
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

## Problèmes suspectés (7)

### A11Y-23 · Mineure · Accessibilité : Lien sans texte explicite

- **Problème** : Le texte du lien ("En savoir plus") ne décrit pas sa destination hors contexte.
- **Pourquoi c'est important** : « Cliquez ici » ou un lien vide ne dit pas où il mène quand on le lit hors de son contexte. Conséquence : Dans la liste des liens d'un lecteur d'écran, ce lien est incompréhensible.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran (liste des liens) ou une synthèse vocale.
- **Où** : index.html, ligne 76

Extrait (secrets masqués) :

```html
<a href="contact.html">En savoir plus</a>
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

### A11Y-24 · Mineure · Accessibilité : Lien sans texte explicite

- **Problème** : Le texte du lien ("En savoir plus") ne décrit pas sa destination hors contexte.
- **Pourquoi c'est important** : « Cliquez ici » ou un lien vide ne dit pas où il mène quand on le lit hors de son contexte. Conséquence : Dans la liste des liens d'un lecteur d'écran, ce lien est incompréhensible.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran (liste des liens) ou une synthèse vocale.
- **Où** : index.html, ligne 81

Extrait (secrets masqués) :

```html
<a href="contact.html">En savoir plus</a>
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

### A11Y-25 · Mineure · Accessibilité : Lien sans texte explicite

- **Problème** : Le texte du lien ("En savoir plus") ne décrit pas sa destination hors contexte.
- **Pourquoi c'est important** : « Cliquez ici » ou un lien vide ne dit pas où il mène quand on le lit hors de son contexte. Conséquence : Dans la liste des liens d'un lecteur d'écran, ce lien est incompréhensible.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran (liste des liens) ou une synthèse vocale.
- **Où** : index.html, ligne 86

Extrait (secrets masqués) :

```html
<a href="contact.html">En savoir plus</a>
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

### A11Y-26 · Mineure · Accessibilité : Champ de formulaire sans étiquette ni instruction

- **Problème** : Le champ &lt;input&gt; est marqué obligatoire (class="obligatoire") mais n'a ni attribut required ni aria-required="true".
- **Pourquoi c'est important** : Sans étiquette, on ne sait pas quoi saisir dans le champ, ni s'il est obligatoire. Conséquence : Le caractère obligatoire n'est pas restitué par les technologies d'assistance : l'erreur n'est découverte qu'à l'envoi du formulaire.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran, personnes avec des troubles cognitifs, et tout le monde quand le placeholder disparaît à la saisie.
- **Où** : inscription.html, ligne 33

Extrait (secrets masqués) :

```html
<input type="text" name="nom" placeholder="Nom" class="obligatoire">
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

- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Effort** : faible
- **Statut** : suspecté (sévérité mineure, confiance moyenne, détecté par python)

### A11Y-27 · Mineure · Accessibilité : Champ de formulaire sans étiquette ni instruction

- **Problème** : Le champ &lt;input&gt; est marqué obligatoire (class="obligatoire") mais n'a ni attribut required ni aria-required="true".
- **Pourquoi c'est important** : Sans étiquette, on ne sait pas quoi saisir dans le champ, ni s'il est obligatoire. Conséquence : Le caractère obligatoire n'est pas restitué par les technologies d'assistance : l'erreur n'est découverte qu'à l'envoi du formulaire.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran, personnes avec des troubles cognitifs, et tout le monde quand le placeholder disparaît à la saisie.
- **Où** : inscription.html, ligne 34

Extrait (secrets masqués) :

```html
<input type="text" name="prenom" placeholder="Prénom" class="obligatoire">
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

- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Effort** : faible
- **Statut** : suspecté (sévérité mineure, confiance moyenne, détecté par python)

### A11Y-28 · Mineure · Accessibilité : Champ de formulaire sans étiquette ni instruction

- **Problème** : Le champ &lt;input&gt; est marqué obligatoire (class="obligatoire") mais n'a ni attribut required ni aria-required="true".
- **Pourquoi c'est important** : Sans étiquette, on ne sait pas quoi saisir dans le champ, ni s'il est obligatoire. Conséquence : Le caractère obligatoire n'est pas restitué par les technologies d'assistance : l'erreur n'est découverte qu'à l'envoi du formulaire.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran, personnes avec des troubles cognitifs, et tout le monde quand le placeholder disparaît à la saisie.
- **Où** : inscription.html, ligne 35

Extrait (secrets masqués) :

```html
<input type="text" name="naissance" placeholder="Date de naissance (JJ/MM/AAAA)" class="obligatoire">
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

- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Effort** : faible
- **Statut** : suspecté (sévérité mineure, confiance moyenne, détecté par python)

### A11Y-29 · Mineure · Accessibilité : Champ de formulaire sans étiquette ni instruction

- **Problème** : Le champ &lt;input&gt; est marqué obligatoire (class="obligatoire") mais n'a ni attribut required ni aria-required="true".
- **Pourquoi c'est important** : Sans étiquette, on ne sait pas quoi saisir dans le champ, ni s'il est obligatoire. Conséquence : Le caractère obligatoire n'est pas restitué par les technologies d'assistance : l'erreur n'est découverte qu'à l'envoi du formulaire.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran, personnes avec des troubles cognitifs, et tout le monde quand le placeholder disparaît à la saisie.
- **Où** : inscription.html, ligne 47

Extrait (secrets masqués) :

```html
<input type="email" name="email" placeholder="E-mail" class="obligatoire">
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

- **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Effort** : faible
- **Statut** : suspecté (sévérité mineure, confiance moyenne, détecté par python)

## Couverture par axe

| Axe | Statut | Fichiers analysés | Confirmés | Suspectés | Erreurs |
|---|---|---:|---:|---:|---:|
| Sécurité | analysé | 12 | 3 | 0 | 0 |
| Accessibilité | analysé | 6 | 22 | 7 | 0 |
| Green IT | analysé | 21 | 19 | 0 | 0 |

## Non-applicabilité

Les trois axes sont applicables à ce dépôt.

## Limites

### Sécurité

- Analyse statique par motifs (expressions régulières) : le flux de données n'est pas suivi d'un fichier à l'autre ; une variable non visible sur la ligne est signalée comme suspectée.
- Dépendances vulnérables (OSV), routes sans autorisation, accès aux ressources d'autrui (IDOR) et CSRF ne sont pas couverts par cette version de l'outil.
- XSS : seules les insertions HTML en JavaScript sont vérifiées (innerHTML, outerHTML, insertAdjacentHTML, document.write, dangerouslySetInnerHTML) ; les sorties de templates non échappées ne le sont pas.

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
