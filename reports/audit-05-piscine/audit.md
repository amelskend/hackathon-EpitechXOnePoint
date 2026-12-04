# Rapport d'audit AuditAI : audit-05-piscine

- **Dépôt audité** : audit-05-piscine
- **Commit audité** : 27b258a3daf1f6840b40080934cf1983cc44e8e6
- **Date du rapport** : 2026-12-04T14:45:34+00:00
- **Modèle** : qwen3.5:4b (local, via Ollama)
- **Outils** : beautifulsoup4, llm, ollama qwen3.5:4b, python

Ce rapport est généré par le reporter Python à partir des seuls résultats validés : le modèle ne rédige aucune partie du rapport.

## Synthèse

**1 problème(s) confirmé(s)** et **0 suspecté(s)**. Chaque case donne : confirmés + suspectés.

| Sévérité | Sécurité | Accessibilité | Green IT | Total |
|---|---:|---:|---:|---:|
| Critique | 0 + 0 | 0 + 0 | 0 + 0 | 0 + 0 |
| Majeure | 0 + 0 | 1 + 0 | 0 + 0 | 1 + 0 |
| Mineure | 0 + 0 | 0 + 0 | 0 + 0 | 0 + 0 |

**Niveau de risque : Modéré** (au moins un problème majeur confirmé, aucun critique). Règle : Élevé si au moins un critique confirmé, Modéré si au moins un majeur confirmé, Faible si uniquement des mineurs confirmés ; les problèmes suspectés ne comptent pas.

Tableau de bord visuel : `dashboard.html` (même dossier). Plan de correction : section « Axes d'amélioration ».

## Vue d'ensemble des problèmes

| ID | Sévérité | Statut | Axe | Problème | Emplacement |
|---|---|---|---|---|---|
| A11Y-01 | Majeure | confirmé | Accessibilité | Image sans alternative textuelle | public/index.html, ligne 68 |

## Couverture par axe

| Axe | Statut | Fichiers analysés | Confirmés | Suspectés | Erreurs |
|---|---|---:|---:|---:|---:|
| Sécurité | analysé | 12 | 0 | 0 | 0 |
| Accessibilité | analysé | 3 | 1 | 0 | 0 |
| Green IT | analysé | 19 | 0 | 0 | 0 |

## Problèmes confirmés (1)

### A11Y-01. Image sans alternative textuelle

- **Axe** : Accessibilité · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : public/index.html, ligne 68
- **Détecté par** : python, llm
- **Description** : La balise &lt;img&gt; n'a pas d'attribut alt : un lecteur d'écran ne peut pas restituer son contenu.
- **Impact** : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Correction recommandée** : Ajouter un alt qui décrit l'information portée par l'image, ou alt="" si elle est purement décorative.

Preuve (secrets masqués) :

```html
<img src="img/plan.svg" width="480" height="300">
```

Correction proposée :

```html
<img src="img/plan.svg" width="480" height="300" alt="Plan du site montrant l'arrêt bus Piscine et la rue des Tilleuls">
```

## Problèmes suspectés (0)

Aucun problème suspecté.

## Axes d'amélioration

Les problèmes sont regroupés par type et classés par priorité : **P1 Immédiat** (critique), **P2 Court terme** (majeur), **P3 À planifier** (mineur). Un problème suspecté est à vérifier avant d'être corrigé. Corriger un type de problème traite toutes ses occurrences.

| Priorité | Axe | Action | Occurrences | Fichiers |
|---|---|---|---:|---:|
| P2 Court terme | Accessibilité | 1. Image sans alternative textuelle | 1 (1 confirmé(s)) | 1 |

### P2 : Court terme (problèmes majeurs : à corriger dans le prochain cycle de développement)

#### 1. Image sans alternative textuelle (Accessibilité)

- **Occurrences** : 1 (1 confirmée(s), 0 suspectée(s)) dans 1 fichier(s) : A11Y-01
- **Pourquoi** : Les personnes aveugles ou malvoyantes perdent l'information portée par l'image.
- **Que faire** : Ajouter un alt qui décrit l'information portée par l'image, ou alt="" si elle est purement décorative.
- **Référence** : [WCAG 2.2 - 1.1.1 Contenu non textuel (RGAA 1.1, 1.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- **Où** :
  - public/index.html, ligne 68 (A11Y-01)

Exemple de correction :

```html
<img src="img/plan.svg" width="480" height="300" alt="Plan du site montrant l'arrêt bus Piscine et la rue des Tilleuls">
```

### Pour compléter l'audit

- 6 fichier(s) n'ont été lus par aucun outil de contenu : voir « Fichiers non analysés » pour les types à couvrir.
- Relancer `python main.py --repo <dépôt>` après les corrections pour vérifier leur effet.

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
