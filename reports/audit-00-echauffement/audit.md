# Rapport d'audit AuditAI : audit-00-echauffement

- **Dépôt audité** : audit-00-echauffement
- **Commit audité** : 21e195e820821ffeaf26a27a31693b718ba310be
- **Date du rapport** : 2026-12-04T15:08:50+00:00
- **Modèle** : qwen3.5:4b, non sollicité pendant cet audit (option --llm absente) (local, via Ollama)
- **Outils** : beautifulsoup4, python
- **Tableau de bord** : `dashboard.html` (même dossier)

Ce rapport est généré par le reporter Python à partir des seuls résultats validés et des catalogues `knowledge/` : le modèle ne rédige aucune partie du rapport.

## Résumé exécutif

1. État global : risque élevé (au moins un problème critique confirmé). 10 problème(s) détecté(s), dont 10 confirmé(s) : 1 critique(s), 3 majeur(s), 6 mineur(s) ; 3 axe(s) sur 3 analysé(s) sans erreur.
2. Risque n°1 : 1 × Secret écrit en clair dans le dépôt (Sécurité, critique). Toute personne qui voit le code peut utiliser ce mot de passe ou cette clé à la place de l'application.
3. Risque n°2 : 2 × Image trop lourde (Green IT, majeure). Une image trop lourde ralentit la page et consomme des données et de l'énergie à chaque visite.
4. Risque n°3 : 1 × Image sans alternative textuelle (Accessibilité, majeure). Une personne aveugle n'entend rien à la place de l'image : l'information qu'elle porte est perdue.
5. Première action : Révoquer la clé ou changer le mot de passe tout de suite (il reste dans l'historique git). (concerne : script.js).

## Synthèse

**10 problème(s) confirmé(s)** et **0 suspecté(s)**. **Niveau de risque : Élevé** (règle : Élevé si au moins un critique confirmé, Modéré si au moins un majeur confirmé, Faible si uniquement des mineurs confirmés). Chaque case donne : confirmés + suspectés.

| Sévérité | Sécurité | Accessibilité | Green IT | Total |
|---|---:|---:|---:|---:|
| Critique | 1 + 0 | 0 + 0 | 0 + 0 | 1 + 0 |
| Majeure | 0 + 0 | 2 + 0 | 1 + 0 | 3 + 0 |
| Mineure | 0 + 0 | 3 + 0 | 3 + 0 | 6 + 0 |

## Plan d'amélioration

Constats regroupés par règle. **Tout de suite** : critiques, et majeurs à effort faible ; **Cette semaine** : autres majeurs ; **Plus tard** : mineurs. Corriger une règle traite toutes ses occurrences.

| Tout de suite (4) | Cette semaine (0) | Plus tard (5) |
|---|---|---|
| 1 × Secret écrit en clair dans le dépôt (effort faible) |  | 1 × Langue de la page absente (effort faible) |
| 2 × Image trop lourde (effort faible) |  | 1 × Structure non restituée : saut de niveau de titre ou étiquette non associée (effort faible) |
| 1 × Image sans alternative textuelle (effort faible) |  | 1 × Champ de formulaire sans étiquette ni instruction (effort faible) |
| 1 × Fonctionnalité non utilisable au clavier (effort faible) |  | 1 × Police externe chargée par la page (effort faible) |
|  |  | 1 × Script externe chargé par la page (effort moyen) |

### Tout de suite (problèmes critiques, et majeurs à effort faible)

#### 1 × Secret écrit en clair dans le dépôt (Sécurité, critique)

- **Où** : script.js
- **Pourquoi** : Toute personne qui voit le code peut utiliser ce mot de passe ou cette clé à la place de l'application.
- **Effort** : faible · **Référence** : [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **Constats** : SEC-01 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Révoquer la clé ou changer le mot de passe tout de suite (il reste dans l'historique git).
  2. Lire la valeur depuis une variable d'environnement.
  3. Ajouter un scanner de secrets (Gitleaks) avant chaque commit.

#### 2 × Image trop lourde (Green IT, majeure)

- **Où** : img/devanture.png, img/logo.png
- **Pourquoi** : Une image trop lourde ralentit la page et consomme des données et de l'énergie à chaque visite.
- **Effort** : faible · **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Constats** : GREEN-01, GREEN-02 (2 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Redimensionner l'image à sa taille d'affichage réelle.
  2. La convertir en WebP ou AVIF et la compresser.
  3. Ajouter loading="lazy" si elle est hors du premier écran.

#### 1 × Image sans alternative textuelle (Accessibilité, majeure)

- **Où** : index.html
- **Pourquoi** : Une personne aveugle n'entend rien à la place de l'image : l'information qu'elle porte est perdue.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Constats** : A11Y-01 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Repérer chaque image signalée.
  2. Ajouter un attribut alt qui dit ce que l'image apporte (pas « image de… »).
  3. Mettre alt="" si l'image est purement décorative.

#### 1 × Fonctionnalité non utilisable au clavier (Accessibilité, majeure)

- **Où** : index.html
- **Pourquoi** : Une fonction utilisable seulement à la souris est inaccessible à qui navigue au clavier.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 2.1.1 Clavier (RGAA 7.3)](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html)
- **Constats** : A11Y-02 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Remplacer l'élément cliquable par un &lt;button&gt; ou un &lt;a href&gt; natif.
  2. À défaut, ajouter tabindex="0", un rôle et la gestion des touches Entrée et Espace.
  3. Tester la page avec la seule touche Tab.

### Plus tard (problèmes mineurs)

#### 1 × Langue de la page absente (Accessibilité, mineure)

- **Où** : index.html
- **Pourquoi** : Sans langue déclarée, la synthèse vocale lit le français avec une prononciation étrangère.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 3.1.1 Langue de la page (RGAA 8.3, 8.4)](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
- **Constats** : A11Y-03 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Ajouter l'attribut lang sur la balise &lt;html&gt;.
  2. Vérifier que chaque page l'a (gabarit commun).

#### 1 × Structure non restituée : saut de niveau de titre ou étiquette non associée (Accessibilité, mineure)

- **Où** : index.html
- **Pourquoi** : Les lecteurs d'écran s'appuient sur les titres et les étiquettes pour parcourir la page : une structure incohérente désoriente.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 1.3.1 Information et relations (RGAA 9.1, 11.1)](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html)
- **Constats** : A11Y-04 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Respecter l'ordre des niveaux de titre (h1, puis h2, puis h3).
  2. Relier chaque label à son champ avec for et id identiques.

#### 1 × Champ de formulaire sans étiquette ni instruction (Accessibilité, mineure)

- **Où** : index.html
- **Pourquoi** : Sans étiquette, on ne sait pas quoi saisir dans le champ, ni s'il est obligatoire.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 3.3.2 Étiquettes ou instructions (RGAA 11.1, 11.2)](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **Constats** : A11Y-05 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Ajouter un &lt;label&gt; visible relié au champ (for = id).
  2. Indiquer les champs obligatoires avec required ou aria-required="true".
  3. Garder le placeholder seulement comme exemple de saisie.

#### 1 × Police externe chargée par la page (Green IT, mineure)

- **Où** : index.html
- **Pourquoi** : Une police chargée depuis un autre site ajoute des requêtes et retarde l'affichage du texte.
- **Effort** : faible · **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Constats** : GREEN-03 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Préférer une police système (system-ui).
  2. Sinon, héberger une seule police en WOFF2, limitée aux graisses utilisées.

#### 1 × Script externe chargé par la page (Green IT, mineure)

- **Où** : index.html
- **Pourquoi** : Un script tiers est téléchargé et exécuté à chaque visite, même s'il sert peu.
- **Effort** : moyen · **Référence** : [RGESN (référentiel général d'écoconception de services numériques)](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Constats** : GREEN-04 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Vérifier si le script est vraiment nécessaire ; sinon le supprimer.
  2. Sinon, l'héberger localement en version minifiée, chargé avec defer.

## Problèmes confirmés (10)

### SEC-01 · Critique · Sécurité : Secret écrit en clair dans le dépôt

- **Problème** : Jeton au format reconnaissable (fournisseur connu) écrit en clair.
- **Pourquoi c'est important** : Toute personne qui voit le code peut utiliser ce mot de passe ou cette clé à la place de l'application. Conséquence : Toute personne ayant accès au dépôt (ou à son historique git) peut réutiliser ce secret pour accéder au service ou à la base de données concernés.
- **Qui est touché** : L'organisation (accès à ses services, coûts), et les utilisateurs dont les données sont protégées par ce secret.
- **Où** : script.js, ligne 1

Extrait (secrets masqués) :

```js
const MAPS_API_KEY = "AIza****";
```

**Comment corriger** :

1. Révoquer la clé ou changer le mot de passe tout de suite (il reste dans l'historique git).
2. Lire la valeur depuis une variable d'environnement.
3. Ajouter un scanner de secrets (Gitleaks) avant chaque commit.

Avant :

```js
const cleCarte = "AIzaSy...";
```

Après :

```js
const cleCarte = process.env.CLE_CARTE;
```

- **Référence** : [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité critique, confiance haute, détecté par python)

### A11Y-01 · Majeure · Accessibilité : Image sans alternative textuelle

- **Problème** : La balise &lt;img&gt; n'a pas d'attribut alt : un lecteur d'écran ne peut pas restituer son contenu.
- **Pourquoi c'est important** : Une personne aveugle n'entend rien à la place de l'image : l'information qu'elle porte est perdue. Conséquence : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Qui est touché** : Personnes aveugles ou malvoyantes qui utilisent un lecteur d'écran.
- **Où** : index.html, ligne 13

Extrait (secrets masqués) :

```html
<img src="img/logo.png" class="logo">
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

### A11Y-02 · Majeure · Accessibilité : Fonctionnalité non utilisable au clavier

- **Problème** : L'élément &lt;div&gt; réagit au clic (onclick) mais ne peut pas recevoir le focus clavier (pas de tabindex).
- **Pourquoi c'est important** : Une fonction utilisable seulement à la souris est inaccessible à qui navigue au clavier. Conséquence : La fonctionnalité est inaccessible aux personnes qui naviguent au clavier.
- **Qui est touché** : Personnes qui ne peuvent pas utiliser de souris (handicap moteur, lecteur d'écran).
- **Où** : index.html, ligne 40

Extrait (secrets masqués) :

```html
<div class="bouton" onclick="ouvrirCommande()">Commander</div>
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

- **Problème** : Image de 3.8 Mo (4014138 octets), au-delà du seuil de 500 Ko.
- **Pourquoi c'est important** : Une image trop lourde ralentit la page et consomme des données et de l'énergie à chaque visite. Conséquence : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Qui est touché** : Tous les visiteurs, surtout sur mobile ou avec une connexion lente ; et l'empreinte environnementale du service.
- **Où** : img/devanture.png (fichier entier)

Extrait (secrets masqués) :

```
Taille mesurée : 3.8 Mo (4014138 octets), 1600 x 1100 px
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

### A11Y-03 · Mineure · Accessibilité : Langue de la page absente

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

### A11Y-04 · Mineure · Accessibilité : Structure non restituée : saut de niveau de titre ou étiquette non associée

- **Problème** : Saut de niveau de titre : &lt;h1&gt; (ligne 14) suivi de &lt;h4&gt;.
- **Pourquoi c'est important** : Les lecteurs d'écran s'appuient sur les titres et les étiquettes pour parcourir la page : une structure incohérente désoriente. Conséquence : La navigation par titres d'un lecteur d'écran donne une structure incohérente.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran ou la navigation par titres.
- **Où** : index.html, ligne 24

Extrait (secrets masqués) :

```html
<h4>Bienvenue</h4>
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

### A11Y-05 · Mineure · Accessibilité : Champ de formulaire sans étiquette ni instruction

- **Problème** : Le champ &lt;input&gt; n'est décrit que par son placeholder.
- **Pourquoi c'est important** : Sans étiquette, on ne sait pas quoi saisir dans le champ, ni s'il est obligatoire. Conséquence : Le placeholder disparaît pendant la saisie et n'est pas toujours restitué comme une étiquette.
- **Qui est touché** : Personnes qui utilisent un lecteur d'écran, personnes avec des troubles cognitifs, et tout le monde quand le placeholder disparaît à la saisie.
- **Où** : index.html, ligne 49

Extrait (secrets masqués) :

```html
<input type="email" name="email" placeholder="Votre e-mail">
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

### GREEN-02 · Mineure · Green IT : Image trop lourde

- **Problème** : Image de 775 Ko (793827 octets), au-delà du seuil de 500 Ko.
- **Pourquoi c'est important** : Une image trop lourde ralentit la page et consomme des données et de l'énergie à chaque visite. Conséquence : Chaque affichage transfère ce poids : temps de chargement, données mobiles et énergie consommée augmentent, surtout sur les réseaux lents.
- **Qui est touché** : Tous les visiteurs, surtout sur mobile ou avec une connexion lente ; et l'empreinte environnementale du service.
- **Où** : img/logo.png (fichier entier)

Extrait (secrets masqués) :

```
Taille mesurée : 775 Ko (793827 octets), 600 x 600 px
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

### GREEN-03 · Mineure · Green IT : Police externe chargée par la page

- **Problème** : Police chargée depuis un domaine externe : https://fonts.googleapis.com/css2?family=Playfair+Display:wght@100..900&amp;family=Lobster&amp;family=Roboto:wght@100;300;400;500;700;900&amp;display=swap
- **Pourquoi c'est important** : Une police chargée depuis un autre site ajoute des requêtes et retarde l'affichage du texte. Conséquence : Requêtes supplémentaires vers un tiers à chaque visite, poids des fichiers de police et affichage retardé du texte.
- **Qui est touché** : Tous les visiteurs, et leur vie privée (le fournisseur voit chaque visite).
- **Où** : index.html, ligne 7

Extrait (secrets masqués) :

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@100..900&family=Lobster&family=Roboto:wght@100;300;400;500;700;900&display=swap">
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

### GREEN-04 · Mineure · Green IT : Script externe chargé par la page

- **Problème** : Script chargé depuis un domaine externe : https://code.jquery.com/jquery-3.7.1.js
- **Pourquoi c'est important** : Un script tiers est téléchargé et exécuté à chaque visite, même s'il sert peu. Conséquence : Requête et exécution d'un script tiers à chaque visite : poids transféré, temps CPU et dépendance à un domaine externe.
- **Qui est touché** : Tous les visiteurs (poids, temps de calcul), et la sécurité si le fournisseur est compromis.
- **Où** : index.html, ligne 9

Extrait (secrets masqués) :

```html
<script src="https://code.jquery.com/jquery-3.7.1.js"></script>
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

## Problèmes suspectés (0)

Aucun problème suspecté.

## Couverture par axe

| Axe | Statut | Fichiers analysés | Confirmés | Suspectés | Erreurs |
|---|---|---:|---:|---:|---:|
| Sécurité | analysé | 3 | 1 | 0 | 0 |
| Accessibilité | analysé | 2 | 5 | 0 | 0 |
| Green IT | analysé | 9 | 4 | 0 | 0 |

## Non-applicabilité

Les trois axes sont applicables à ce dépôt.

## Limites

### Sécurité

- Analyse statique par motifs (expressions régulières) : le flux de données n'est pas suivi d'un fichier à l'autre ; une variable non visible sur la ligne est signalée comme suspectée.
- Dépendances vulnérables (OSV), routes sans autorisation, accès aux ressources d'autrui (IDOR) et CSRF ne sont pas couverts par cette version de l'outil.
- XSS : seules les insertions HTML en JavaScript sont vérifiées (innerHTML, outerHTML, insertAdjacentHTML, document.write, dangerouslySetInnerHTML) ; les sorties de templates non échappées ne le sont pas.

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
