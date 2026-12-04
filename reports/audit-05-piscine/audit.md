# Rapport d'audit AuditAI : audit-05-piscine

- **Dépôt audité** : audit-05-piscine
- **Commit audité** : 27b258a3daf1f6840b40080934cf1983cc44e8e6
- **Date du rapport** : 2026-12-04T14:11:36+00:00
- **Modèle** : qwen3.5:4b (local, via Ollama)
- **Outils** : beautifulsoup4, llm, ollama qwen3.5:4b, python

Ce rapport est généré par le reporter Python à partir des seuls résultats validés : le modèle ne rédige aucune partie du rapport.

## Synthèse

**2 problème(s) confirmé(s)** et **0 suspecté(s)**. Chaque case donne : confirmés + suspectés.

| Sévérité | Sécurité | Accessibilité | Green IT | Total |
|---|---:|---:|---:|---:|
| Critique | 1 + 0 | 0 + 0 | 0 + 0 | 1 + 0 |
| Majeure | 0 + 0 | 1 + 0 | 0 + 0 | 1 + 0 |
| Mineure | 0 + 0 | 0 + 0 | 0 + 0 | 0 + 0 |

## Couverture par axe

| Axe | Statut | Fichiers analysés | Confirmés | Suspectés | Erreurs |
|---|---|---:|---:|---:|---:|
| Sécurité | analysé | 12 | 1 | 0 | 0 |
| Accessibilité | analysé | 3 | 1 | 0 | 0 |
| Green IT | analysé | 19 | 0 | 0 | 0 |

## Problèmes confirmés (2)

### SEC-01. Secret écrit en clair dans le dépôt

- **Axe** : Sécurité · **Sévérité** : Critique · **Confiance** : moyenne
- **Emplacement** : .env.example, ligne 4
- **Détecté par** : python
- **Description** : Valeur littérale affectée à « JWT\_SECRET », nom désignant un secret.
- **Impact** : Toute personne ayant accès au dépôt (ou à son historique git) peut réutiliser ce secret pour accéder au service ou à la base de données concernés.
- **Référence** : [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **Correction recommandée** : Retirer la valeur du code, la révoquer puis la régénérer (elle reste dans l'historique git), et la lire depuis une variable d'environnement ou un gestionnaire de secrets.

Preuve (secrets masqués) :

```
JWT_SECRET=remp****
```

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

## Non-applicabilité

Les trois axes sont applicables à ce dépôt.

## Limites

### Sécurité

- Analyse statique par motifs (expressions régulières) : le flux de données n'est pas suivi d'un fichier à l'autre ; une variable non visible sur la ligne est signalée comme suspectée.
- Dépendances vulnérables (OSV), routes sans autorisation, CSRF et XSS ne sont pas couverts par cette version minimale de l'outil.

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

Aucun fichier exclu de l'analyse n'a été signalé.
