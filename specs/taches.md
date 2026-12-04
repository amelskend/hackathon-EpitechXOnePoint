# Découpage des tâches d'AuditAI

Règles du découpage :
- Chaque tâche dure **30 minutes maximum**.
- Chaque tâche a **un seul responsable**. Les autres membres peuvent aider, mais c'est le responsable qui la termine.
- Ordre : **P0 d'abord**, puis P1, puis P2 (constitution, article 10).
- Une tâche ne commence que lorsque ses dépendances sont terminées.

**Recalage à 10h35** : l'équipe a environ 40 minutes de retard sur le planning du §9 de `specs/Plan.md`. Les créneaux du matin sont décalés de 40 minutes, sans changer l'ordre ni les priorités. La pause déjeuner est décalée à **13h10–14h10** et sert au premier passage des deux audits évalués (T19b). L'après-midi est resserré pour garder le push final avant **16h45**.

## Équipe
| Membre | Axe | Responsabilités communes |
|---|---|---|
| **M1** | Sécurité | Schéma JSON, validator, tests de permissions |
| **M2** | Accessibilité | Reporter, contrôle des rapports, README |
| **M3** | Green IT | Chronométrage, explorer, runner, `main.py`, `opencode.json`, `requirements.txt`, intégration et push |

M3 est le seul à modifier `opencode.json` et `requirements.txt`. Les autres lui envoient leurs demandes.

---

## P0 : chemin critique (workflow et deux rapports évalués)

### 10h35–11h00 : mesure et mise en place
| ID | Créneau | Resp. | Tâche | Fichiers | Dépend de | Critère de fin |
|---|---|---|---|---|---|---|
| T00 | 10h35–10h45 | M3 | **Chronométrer** `opencode run --agent security` sur audit-00 avec `qwen3.5:4b` (machine à 100 % CPU). Utiliser un agent minimal provisoire (exemple du §6B du Plan), qui sera remplacé par T04. Si l'exécution est longue, la laisser tourner en arrière-plan pendant T01 | `.opencode/agents/security.md` (provisoire) | clone d'audit-00 | Durée mesurée et qualité du JSON (exploitable ou non) notées pour D1 |
| T01 | 10h45–10h55 | M3 | Créer le repo GitHub, la branche `main` et le `.gitignore`, le venv, cloner les 6 cibles, vérifier `opencode --version` et `ollama list`. M2 aide (repo et clones) | `.gitignore`, `targets/` (non commité) | — | Les 3 machines ont le venv et les 6 clones |
| T02 | 10h35–10h55 | M1 | Figer le contrat : schéma d'un finding et de la réponse d'agent, signatures des 4 interfaces Python | `schemas/finding.schema.json` | — | Le schéma est validé par les 3 membres |
| T03 | 10h45–10h55 | M3 | Configurer le modèle et les permissions (lecture, recherche, scanners uniquement), lister les dépendances Python (dont `requests` pour la bascule Ollama) | `opencode.json`, `requirements.txt` | T01 | `opencode run` répond avec `qwen3.5:4b` et `pip install -r requirements.txt` passe |
| T03b | 10h55–11h00 | M3 | **Push du squelette** : arborescence du §3 du Plan (dossiers vides avec `.gitkeep`), `specs/`, `CLAUDE.md`, schéma, `opencode.json`, `requirements.txt`. Chacun crée ensuite sa branche `feat/security`, `feat/accessibility` ou `feat/green-it` | arborescence | T01, T02, T03 | Le squelette est sur GitHub avant 11h00 et les 3 branches sont créées |

### 11h00–12h10 : les trois axes en parallèle
| ID | Créneau | Resp. | Tâche | Fichiers | Dépend de | Critère de fin |
|---|---|---|---|---|---|---|
| T04 | 11h00–11h30 | M1 | Prompt de l'agent sécurité et catalogue (CWE-89, CWE-79, CWE-798, CWE-862) | `.opencode/agents/security.md`, `knowledge/security.json` | T03b | Chaque fiche a un identifiant, une condition, des exceptions, une vérification, une correction et une URL officielle |
| T05 | 11h30–12h00 | M1 | Outils sécurité minimaux : routes Express, EJS non échappé, motifs de secrets masqués | `tools/security_tools.py` | T04 | Les outils renvoient des indices avec fichier et ligne, et aucun secret en clair |
| T06 | 12h00–12h10 | M1 | Lancer l'agent sécurité seul sur audit-00 (via OpenCode, ou via l'API Ollama si D1 = bascule) | — | T05, D1 | La sortie JSON respecte le schéma |
| T07 | 11h00–11h30 | M2 | Prompt de l'agent accessibilité et catalogue (WCAG 1.1.1, 1.4.3, 2.1.1, 3.3.2, 4.1.2) | `.opencode/agents/accessibility.md`, `knowledge/accessibility.json` | T03b | Fiches complètes avec URL WCAG ou RGAA |
| T08 | 11h30–12h00 | M2 | Outils accessibilité avec BeautifulSoup : alt, labels, titres, noms accessibles | `tools/accessibility_tools.py` | T07 | Les outils détectent les cas sur un HTML de test, avec fichier et ligne |
| T09 | 12h00–12h10 | M2 | Lancer l'agent accessibilité seul sur audit-00 (OpenCode ou API Ollama selon D1) | — | T08, D1 | La sortie JSON respecte le schéma |
| T10 | 11h00–11h30 | M3 | Explorer : inventaire `git ls-files`, catégories, priorisation, exclusions tracées | `core/__init__.py`, `core/explorer.py` | T03b | `explore()` renvoie l'inventaire d'audit-00 avec les fichiers exclus et leur raison |
| **D1** | **11h15** (5 min) | M3 (avec tous) | **Point de décision** à partir des mesures de T00 : si une exécution dépasse 5 min ou si le JSON est inexploitable, on bascule `run_agent()` vers l'API Ollama directe (constitution, article 10). Sinon, on garde OpenCode | `docs/improvement-log.md` | T00 | Décision notée avec la mesure et annoncée aux 3 membres |
| T11 | 11h30–12h00 | M3 | Prompt de l'agent Green IT, catalogue RGESN et outils de mesure (pathlib, Pillow) | `.opencode/agents/green-it.md`, `knowledge/green-it.json`, `tools/green_tools.py` | T10 | Tailles et dimensions réellement mesurées, aucune estimation CO2 |
| T12 | 12h00–12h10 | M3 | Lancer l'agent Green IT seul sur audit-00 (OpenCode ou API Ollama selon D1) | — | T11, D1 | La sortie JSON respecte le schéma |

### 12h10–13h10 : intégration
| ID | Créneau | Resp. | Tâche | Fichiers | Dépend de | Critère de fin |
|---|---|---|---|---|---|---|
| T13 | 12h10–12h40 | M3 | Runner selon D1. Mode OpenCode : `subprocess` avec liste d'arguments, `shutil.which`, extraction du JSON métier. Mode Ollama : appel HTTP local, un fichier et une catégorie par appel, `think=False`, `format="json"`, prompts lus dans `.opencode/agents/*.md`. Dans les deux cas : timeout et sauvegarde partielle par axe | `core/runner.py` | T06, T09, T12 | `run_agent()` renvoie le JSON d'un axe, et une panne va dans `errors` |
| T14 | 12h40–13h00 | M3 | CLI `--repo` (et `--axis` en option) qui enchaîne explore, run, validate et report | `main.py` | T13 | `python main.py --repo targets/audit-00-echauffement` va jusqu'au bout |
| T15 | 12h10–12h40 | M1 | Validator déterministe : schéma, chemin dans le dépôt, fichier et lignes existants, concordance de l'extrait, déduplication, rejets motivés | `core/validator.py` | T02 | Un finding avec une ligne inventée est rejeté avec son motif |
| T17 | 12h10–12h40 | M2 | Reporter : `findings.json`, `coverage.json`, `audit.md` | `core/reporter.py` | T02 | Le rapport contient toutes les sections de l'US5 |
| T18 | 12h40–13h00 | M2 | Reporter : masquage des secrets, sections Limites, Erreurs et Non-applicabilité | `core/reporter.py` | T17 | Aucun secret en clair, et un axe en erreur est visible |
| T19 | 13h00–13h10 | M3 | Lancer l'audit complet d'audit-00, fusionner les branches, faire le premier push | `reports/audit-00-echauffement/` | T14, T15, T18 | Les 3 fichiers de rapport sont générés et poussés sur GitHub |

M1 est libre de 12h40 à 13h00 : aide à la fusion des branches et à T19.

### 13h10–14h10 : premier passage des audits évalués (pendant la pause)
| ID | Créneau | Resp. | Tâche | Fichiers | Dépend de | Critère de fin |
|---|---|---|---|---|---|---|
| T19b | 13h10–14h10 (lancement 5 min, puis exécution sans surveillance) | M3 (finale, sur sa machine) et M1 (piscine, sur sa machine) | **Premier passage** : `python main.py --repo targets/audit-finale` et `python main.py --repo targets/audit-05-piscine`, lancés juste avant la pause. Au retour, commiter les rapports tels quels : ils constituent le **rendu de secours** | `reports/audit-finale/`, `reports/audit-05-piscine/` | T19 | Les 2 rapports (même partiels, avec leurs `errors`) sont commités et poussés avant 14h20 |

### 14h50–16h45 : relances améliorées et livraison
| ID | Créneau | Resp. | Tâche | Fichiers | Dépend de | Critère de fin |
|---|---|---|---|---|---|---|
| T20 | 14h50–15h20 | M3 | **Relance améliorée** d'`audit-finale` : copier d'abord le rapport de T19b (par exemple dans `reports/audit-finale/v1/`), relancer, puis garder la meilleure version | `reports/audit-finale/` | T19b, T25–T28 | Le rapport retenu est commité et le précédent est conservé |
| T21 | 14h50–15h20 | M1 | **Relance améliorée** d'`audit-05-piscine`, même démarche | `reports/audit-05-piscine/` | T19b, T25–T28 | Le rapport retenu est commité et le précédent est conservé |
| T22 | 15h20–15h50 | M2 | Contrôler les deux rapports retenus avec les scripts : JSON valide, 3 axes présents, erreurs et limites explicites. Pas d'audit manuel | — | T20, T21 | La liste des anomalies est transmise au responsable concerné, ou « RAS » |
| T23 | 16h00–16h30 | M2 | README : installation, modèle, mode d'exécution retenu en D1, commandes, architecture, limites | `README.md` | T19 | Un membre reproduit un audit uniquement en suivant le README |
| T24 | 16h30–16h45 | M3 | Checklist de livraison (spec §5), vérifier qu'aucun secret, clone ni venv n'est commité, push final | — | Tout le P0 | Le dernier commit est visible sur GitHub avant 16h45 |

---

## P1 : preuves, références, validation, régression

L'après-midi a perdu 40 minutes. Les tâches P1 sont resserrées. Si l'une d'elles déborde, on l'arrête : le P0 passe avant.

| ID | Créneau | Resp. | Tâche | Fichiers | Dépend de | Critère de fin |
|---|---|---|---|---|---|---|
| T25 | 14h10–14h35 | M1 | Entraînement sur audit-02 (sécurité) : identifier une erreur générique, ajouter la règle, une fixture positive et une négative | `knowledge/security.json`, `tests/fixtures/`, `docs/improvement-log.md` | T19 | Entrée complète dans le journal, avec avant/après |
| T26 | 14h10–14h35 | M2 | Entraînement sur audit-01 (accessibilité) : même démarche | `knowledge/accessibility.json`, `tests/fixtures/`, `docs/improvement-log.md` | T19 | Entrée complète dans le journal, avec avant/après |
| T27 | 14h10–14h35 | M3 | Entraînement sur audit-04 (Green IT, budget pour `dist/` et code généré) : même démarche | `knowledge/green-it.json`, `core/explorer.py`, `docs/improvement-log.md` | T19 | `dist/` ne sature plus l'analyse et les exclusions sont tracées |
| T28 | 14h35–14h50 | M1 | Intégrer Gitleaks avec `--redact` (si installé, sinon le noter dans les limites) | `tools/security_tools.py` | T05 | Aucune valeur de secret dans la sortie |
| T30 | 14h35–15h05 | M2 | Tests de non-régression sur les fixtures (avancé dans le créneau où M2 attend les relances) | `tests/test_regression.py` | T25, T26, T27 | Les tests passent |
| T29 | 15h20–15h45 | M1 | Recherche OSV des dépendances (version du lockfile). Le validator n'accepte que les références du catalogue ou d'OSV | `tools/security_tools.py`, `core/validator.py` | T15 | Une référence inventée est remplacée par `null` |
| T31 | 15h20–15h50 | M3 | Tests de l'explorer, checkpoints et reprise du runner | `tests/test_explorer.py`, `core/runner.py` | T13 | Les tests passent, et un axe peut être relancé seul |
| T32 | 15h45–16h00 | M1 | Tests du validator : ligne réelle ou inexistante, extrait concordant ou non | `tests/test_validator.py` | T15 | Les tests passent |
| T16 | 16h00–16h20 | M1 | Test des permissions sur une fixture : une action autorisée réussit, une interdite échoue, une prompt injection synthétique n'est pas suivie (passé de P0 à P1) | `tests/fixtures/` | T03 | Les 3 vérifications sont documentées dans le commit |
| T33 | 16h00–16h30 | M3 | Si des corrections génériques ont été faites après T20/T21 : conserver les rapports actuels, relancer finale et piscine | `reports/` | T29 à T32 | Les nouveaux rapports sont au moins aussi bons, sinon on garde les anciens |

---

## P2 : uniquement une fois le P0 assuré (T20 à T22 terminées et poussées)

| ID | Resp. | Tâche | Fichiers |
|---|---|---|---|
| T34 | M1 | Agent de validation contextuelle facultative (provenance des entrées, protections, sévérité) | `.opencode/agents/validator.md` |
| T35 | M1 | Intégration de Semgrep (JS/TS) | `tools/security_tools.py` |
| T36 | M1 | Export SARIF | `core/reporter.py` |
| T37 | M2 | Rapport HTML à partir des mêmes données validées | `core/reporter.py` |
| T38 | M3 | Cache des résultats par fichier et par commit | `core/runner.py` |
| T39 | M2 | Métriques avancées : précision et rappel sur fixtures, taux de preuves vérifiées | `core/reporter.py`, `tests/` |

---

## Vue d'ensemble par membre

| Créneau | M1 (Sécurité) | M2 (Accessibilité) | M3 (Green IT et intégration) |
|---|---|---|---|
| 10h35–11h00 | T02 | aide T01 | T00, T01, T03, T03b |
| 11h00–12h10 | T04, T05, T06 | T07, T08, T09 | T10, **D1 à 11h15**, T11, T12 |
| 12h10–13h10 | T15, aide T19 | T17, T18 | T13, T14, T19 |
| 13h10–14h10 | Pause, piscine (T19b) en cours | Pause | Pause, finale (T19b) en cours |
| 14h10–14h50 | T25, T28 | T26, T30 | T27 |
| 14h50–15h20 | T21 | T30 (fin), attente | T20 |
| 15h20–16h00 | T29, T32 | T22 | T31 |
| 16h00–16h30 | T16 | T23 | T33 |
| 16h30–16h45 | aide T24 | aide T24 | T24 |
