# Rapport d'audit AuditAI : audit-05-piscine

- **Dépôt audité** : audit-05-piscine
- **Commit audité** : 27b258a3daf1f6840b40080934cf1983cc44e8e6
- **Date du rapport** : 2026-12-04T15:34:33+00:00
- **Modèle** : qwen3.5:4b (local, via Ollama)
- **Outils** : beautifulsoup4, llm, ollama qwen3.5:4b, python
- **Tableau de bord** : `dashboard.html` (même dossier)

Ce rapport est généré par le reporter Python à partir des seuls résultats validés et des catalogues `knowledge/` : le modèle ne rédige aucune partie du rapport.

## Résumé exécutif

1. État global : risque modéré (au moins un problème majeur confirmé, aucun critique). 1 problème(s) détecté(s), dont 1 confirmé(s) : 0 critique(s), 1 majeur(s), 0 mineur(s) ; 3 axe(s) sur 3 analysé(s) sans erreur.
2. Risque n°1 : 1 × Image sans alternative textuelle (Accessibilité, majeure). Une personne aveugle n'entend rien à la place de l'image : l'information qu'elle porte est perdue.
3. Première action : Repérer chaque image signalée. (concerne : public/index.html).

## Synthèse

**1 problème(s) confirmé(s)** et **0 suspecté(s)**. **Niveau de risque : Modéré** (règle : Élevé si au moins un critique confirmé, Modéré si au moins un majeur confirmé, Faible si uniquement des mineurs confirmés). Chaque case donne : confirmés + suspectés.

| Sévérité | Sécurité | Accessibilité | Green IT | Total |
|---|---:|---:|---:|---:|
| Critique | 0 + 0 | 0 + 0 | 0 + 0 | 0 + 0 |
| Majeure | 0 + 0 | 1 + 0 | 0 + 0 | 1 + 0 |
| Mineure | 0 + 0 | 0 + 0 | 0 + 0 | 0 + 0 |

## Plan d'amélioration

Constats regroupés par règle. **Tout de suite** : critiques, et majeurs à effort faible ; **Cette semaine** : autres majeurs ; **Plus tard** : mineurs. Corriger une règle traite toutes ses occurrences.

| Tout de suite (1) | Cette semaine (0) | Plus tard (0) |
|---|---|---|
| 1 × Image sans alternative textuelle (effort faible) |  |  |

### Tout de suite (problèmes critiques, et majeurs à effort faible)

#### 1 × Image sans alternative textuelle (Accessibilité, majeure)

- **Où** : public/index.html
- **Pourquoi** : Une personne aveugle n'entend rien à la place de l'image : l'information qu'elle porte est perdue.
- **Effort** : faible · **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Constats** : A11Y-01 (1 confirmé(s), 0 suspecté(s) à vérifier d'abord)
- **Étapes** :
  1. Repérer chaque image signalée.
  2. Ajouter un attribut alt qui dit ce que l'image apporte (pas « image de… »).
  3. Mettre alt="" si l'image est purement décorative.

## Problèmes confirmés (1)

### A11Y-01 · Majeure · Accessibilité : Image sans alternative textuelle

- **Problème** : La balise &lt;img&gt; n'a pas d'attribut alt : un lecteur d'écran ne peut pas restituer son contenu.
- **Pourquoi c'est important** : Une personne aveugle n'entend rien à la place de l'image : l'information qu'elle porte est perdue. Conséquence : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Qui est touché** : Personnes aveugles ou malvoyantes qui utilisent un lecteur d'écran.
- **Où** : public/index.html, ligne 68

Extrait (secrets masqués) :

```html
<img src="img/plan.svg" width="480" height="300">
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
<img src="img/plan.svg" width="480" height="300" alt="Plan du site montrant l'arrêt bus Piscine et la rue des Tilleuls">
```

- **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Effort** : faible
- **Statut** : confirmé (sévérité majeure, confiance haute, détecté par python, llm)

## Problèmes suspectés (0)

Aucun problème suspecté.

## Couverture par axe

| Axe | Statut | Fichiers analysés | Confirmés | Suspectés | Erreurs |
|---|---|---:|---:|---:|---:|
| Sécurité | analysé | 12 | 0 | 0 | 0 |
| Accessibilité | analysé | 3 | 1 | 0 | 0 |
| Green IT | analysé | 19 | 0 | 0 | 0 |

## Non-applicabilité

Les trois axes sont applicables à ce dépôt.

## Limites

### Sécurité

- Analyse statique par motifs (expressions régulières) : le flux de données n'est pas suivi d'un fichier à l'autre ; une variable non visible sur la ligne est signalée comme suspectée.
- Dépendances vulnérables (OSV), routes sans autorisation, accès aux ressources d'autrui (IDOR) et CSRF ne sont pas couverts par cette version de l'outil.
- XSS : seules les insertions HTML en JavaScript sont vérifiées (innerHTML, outerHTML, insertAdjacentHTML, document.write, dangerouslySetInnerHTML) ; les sorties de templates non échappées ne le sont pas.

### Accessibilité

- Contraste (WCAG 1.4.3) mesuré seulement quand color et background-color sont écrits en dur dans la même règle CSS ; héritage et superposition réels non vérifiés. 5 règle(s) CSS avec une couleur de texte non mesurable statiquement (fond absent, variable, transparence) : à vérifier manuellement.
- Analyse statique du code source : le rendu réel dans le navigateur n'est pas vérifié.
- Focus visible, ordre de tabulation et gestionnaires JavaScript (addEventListener) ne sont pas vérifiés.
- Confirmation par le modèle local qwen3.5:4b : 1 constat(s) sur 1 soumis (option --llm).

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

6 fichier(s) non analysé(s). Liste complète dans coverage.json.

| Raison | Nombre | Exemples |
|---|---:|---|
| type « .gitattributes » couvert par aucun outil de contenu | 1 | .gitattributes |
| type « .gitignore » couvert par aucun outil de contenu | 1 | .gitignore |
| documentation, non analysée | 1 | README.md |
| image : poids mesuré par Green IT, contenu non analysé | 3 | public/img/logo.svg, public/img/plan.svg, public/img/vague.svg |
