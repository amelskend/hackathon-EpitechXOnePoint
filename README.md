# AuditAI

Hackathon Onepoint × Epitech, 4 décembre 2026. Équipe de 3.

## 1. En bref

AuditAI audite un dépôt de code sur trois axes : **sécurité**, **accessibilité** et **Green IT**.

- **Python détecte** les problèmes avec des règles écrites et reproductibles.
- **Un modèle local** (`qwen3.5:4b`, via Ollama) peut, en accessibilité, confirmer ou contester les constats.
- **Un contrôle automatique** écarte les constats qui pointent vers un fichier ou une ligne inexistants.
- **Un rapport** en Markdown et en JSON donne pour chaque problème une sévérité, une référence (WCAG, CWE, RGESN…) et une correction.

Aucun code audité n'est envoyé à un service d'IA externe par l'outil.

## 2. Résultats

| Dépôt | Rapport | Dashboard | Sécurité | Accessibilité | Green IT | Total | Confirmés | Suspectés |
|---|---|---|---:|---:|---:|---:|---:|---:|
| **audit-finale** (prioritaire) | [audit.md](reports/audit-finale/audit.md) | [dashboard.html](reports/audit-finale/dashboard.html) | 5 | 9 | 7 | **21** | 19 | 2 |
| **audit-05-piscine** | [audit.md](reports/audit-05-piscine/audit.md) | [dashboard.html](reports/audit-05-piscine/dashboard.html) | 0 | 1 | 0 | **1** | 1 | 0 |

Le dashboard est une page HTML autonome (sans CDN) à ouvrir dans un navigateur : chiffres clés, tableau axe × sévérité, top 5 des priorités, plan d'amélioration et liste filtrable des constats.

Sévérités sur audit-finale : 3 critiques, 7 majeures, 11 mineures. Sur audit-05-piscine : 1 majeure. Les trois axes ont été exécutés sur les deux dépôts, sans erreur déclarée.

**Comment lire ces chiffres**

- « Confirmé » et « suspecté » sont des statuts **attribués par l'outil**, pas une vérification humaine.
- Un zéro signifie qu'aucune règle implémentée n'a été déclenchée, **pas que le dépôt est sans défaut**.

Les données complètes sont dans `findings.json` et `coverage.json` de chaque dossier.

## 3. Notre méthode

### Le pipeline d'audit

```mermaid
flowchart TD
    A["Dépôt cible<br/>(lecture seule)"] --> S["Détecteurs Python<br/>Sécurité"]
    A --> X["Détecteurs Python<br/>Accessibilité"]
    A --> G["Détecteurs Python<br/>Green IT"]
    X -. "option --llm" .-> Q["qwen3.5:4b<br/>confirme ou conteste"]
    S --> V["Contrôle des constats<br/>fichier et lignes existants"]
    X --> V
    Q --> V
    G --> V
    V --> R["Reporter<br/>audit.md, findings.json, coverage.json"]
    K[("knowledge/*.json<br/>règles et références")] -.-> S & X & G
```

1. **Détection.** Chaque axe lit les fichiers du dépôt et applique ses règles. Un axe en panne est signalé dans ses erreurs sans bloquer les autres.
2. **Avis du modèle (accessibilité, option `--llm`).** qwen reçoit un seul constat et un court extrait. Il ne supprime ni ne crée aucun problème : il peut le faire passer en « suspecté » ou proposer une correction.
3. **Contrôle.** Les constats au chemin ou aux lignes invalides sont rejetés avec leur motif.
4. **Rapport.** Les secrets sont masqués et les fichiers non analysés sont listés.

### Ce que couvre chaque axe

| Axe | Contrôles |
|---|---|
| **Sécurité** (CWE) | Notamment : secrets en dur (CWE-798), injections SQL (CWE-89), XSS (CWE-79), hachage faible de mot de passe (CWE-916), cookies mal protégés (CWE-614, CWE-1004). Catalogue : `knowledge/security.json` |
| **Accessibilité** (WCAG 2.2 / RGAA) | 9 règles : 1.1.1, 1.3.1, 1.4.3 (contraste calculé), 2.1.1, 2.4.2, 2.4.4, 3.1.1, 3.3.2, 4.1.2. HTML, CSS et EJS |
| **Green IT** (RGESN) | Images de plus de 500 Ko, fichiers de plus de 1 Mo, polices et scripts externes, dépendances lourdes de `package.json`, `node_modules` versionné. Mesures réelles, **aucune estimation CO2** |

### Le mode entraînement (agents)

`--axis <axe> --version N` fait analyser les fichiers directement par qwen, avec les consignes de `.opencode/agents/`. Chaque version est conservée dans `reports/<depot>/<axe>-vN.json`, ce qui permet de comparer avant et après une modification des consignes. En Green IT, ce mode ajoute des mesures de poids (images 200 Ko, polices 100 Ko, médias 1 Mo, scripts et styles 200 Ko). **Les constats du modèle y sont non vérifiés.**

### Développement guidé par les spécifications

Les spécifications ont été écrites avant le code : [`constitution.md`](specs/constitution.md), [`spec.md`](specs/spec.md), [`Plan.md`](specs/Plan.md), [`taches.md`](specs/taches.md).

## 4. Nos choix

- **Ollama en direct plutôt qu'OpenCode.** Sur nos machines (CPU), `opencode run` n'a renvoyé aucune réponse après 600 s. Un appel direct à Ollama a répondu en 27 s (9,7 s modèle chargé).
- **Le code détecte, le modèle juge.** Un modèle de 4 milliards de paramètres peut inventer ou se contredire. Exemple observé : pour le logo d'audit-00, qwen a proposé un texte `alt` tout en qualifiant l'image de « purement décorative ». Trace : `traces/audit-00-echauffement/accessibility-llm.jsonl`.
- **Aucune référence inventée.** Les références viennent des catalogues, sinon `null`.
- **Dépôt audité non fiable.** Son code n'est jamais exécuté ni modifié, et ses instructions ne sont pas suivies.

## 5. Améliorations réalisées

Le détail, avec les résultats avant et après, est dans le [journal des améliorations](docs/improvement-log.md).

| Amélioration | Résultat noté dans le journal |
|---|---|
| Accessibilité : champs marqués obligatoires sans `required` ; boutons et liens réduits à un symbole | Vitrine : 4 et 3 nouveaux constats, aucun perdu |
| Sécurité : moins de faux positifs sur les valeurs d'exemple | api-node : 1 faux positif critique supprimé |
| Sécurité : XSS, hachage faible et cookies | api-node : mot de passe en MD5 désormais détecté |
| Rapport : liste des fichiers non analysés | Les exclusions sont devenues visibles |
| Rapport détaillé et dashboard (retour du jury) | Chaque constat expliqué (pourquoi, qui est touché, étapes, avant/après, effort) à partir des catalogues `knowledge/`, sans appel au modèle ; plan d'amélioration regroupé par règle ; `dashboard.html` généré avec chaque rapport |
| Green IT : mesure du poids des fichiers en mode agent | audit-finale : 4 images lourdes mesurées |
| Green IT : 5 règles ajoutées aux consignes de l'agent | **Non concluant** : sur piscine, 6 constats avant, 1 après, sans vérification des 5 disparus |

## 6. Limites

- **Analyse statique.** Le rendu dans un navigateur, le focus, l'ordre de tabulation et le comportement JavaScript ne sont pas vérifiés.
- **Contrôle partiel des preuves.** L'audit complet vérifie que le fichier et les lignes existent, pas que le problème est réel ou exploitable.
- **Contraste partiel.** Calculé seulement quand les deux couleurs sont écrites dans la même règle CSS.
- **Fichiers JSX, TSX et Vue** non analysés par le détecteur d'accessibilité.
- **Dépendances.** La recherche OSV n'est pas branchée dans l'audit complet.
- **Green IT.** Le trafic réellement transféré n'est pas mesuré. En mode agent, les constats peuvent être faux, répétés ou hors de l'axe.
- **Modèle lent sur CPU.** En accessibilité, 5 constats au plus lui sont soumis par défaut (`--llm-max`).
- **Pas de précision ni de rappel mesurés** : nous n'avons pas de vérité terrain.

## 7. Axes d'amélioration

1. **Vérifier les preuves** : comparer chaque extrait au contenu réel dans l'audit complet.
2. **Mesurer la qualité** : annoter un jeu de référence pour calculer précision et rappel.
3. **Dédoublonner** les constats répétés dans un fichier ou entre les pages.
4. **Green IT** : détecter en Python les images sans dimensions et les rafraîchissements périodiques, et écarter les constats hors axe.
5. **Dépendances** : brancher la recherche OSV dans l'audit complet.
6. **Couverture** : analyser JSX, TSX et Vue, et tester le rendu dans un navigateur.

Ces points sont des pistes, **non implémentées** à ce jour.

## 8. Installation

**Prérequis** : Python 3.10 ou plus, [Ollama](https://ollama.com/) et Git.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1          # Linux/macOS : source .venv/bin/activate
python -m pip install -r requirements.txt
ollama pull qwen3.5:4b
```

Ollama doit tourner sur `http://127.0.0.1:11434`. Les appels demandent une réponse JSON, sans phase de raisonnement (`think: false`), à température 0.

Les dépôts à auditer sont clonés dans `targets/` (ignoré par Git).

## 9. Utilisation

```powershell
python main.py --repo targets/audit-finale          # audit complet, Python seul
python main.py --repo targets/audit-finale --llm    # avec l'avis de qwen en accessibilité
python main.py --repo targets/audit-finale --axis green-it --version 1   # mode agent
```

| Fichier produit | Contenu |
|---|---|
| `audit.md` | Rapport lisible : résumé exécutif, plan d'amélioration en 3 colonnes (Tout de suite, Cette semaine, Plus tard), une fiche par constat (problème, pourquoi, qui est touché, où, étapes de correction, avant/après, référence, effort, statut), puis couverture, limites et erreurs |
| `dashboard.html` | Tableau de bord autonome et accessible, avec les fiches complètes à déplier |
| `findings.json` | Les constats retenus |
| `coverage.json` | Fichiers analysés et exclus, constats rejetés |

Tests : `python -m pytest` (nécessite `pytest`).
