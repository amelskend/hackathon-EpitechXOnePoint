# AuditAI — consignes pour Claude et OpenCode

## Projet
AuditAI est un workflow autonome qui audite un dépôt de code sur trois axes : sécurité, accessibilité et Green IT.
Il vérifie chaque preuve, puis génère un rapport sourcé (Markdown + JSON) avec sévérité et correction.
Hackathon Onepoint × Epitech (04/12/2026). Deux rapports sont évalués : `audit-finale` (prioritaire) et `audit-05-piscine`.

## Règle n°1 : lire `specs/` avant toute tâche
Ordre de lecture : `specs/constitution.md` → `specs/spec.md` → `specs/Plan.md` → `specs/taches.md`.
En cas de conflit, la constitution prévaut.

## Stack
- Python (venv `.venv/`) pour l'orchestration et les vérifications déterministes.
- Modèles configurables par agent :
  - Ollama `qwen3.5:4b` pour les audits locaux.
  - OpenAI GPT via OpenCode pour les audits distants autorisés.
- Les agents peuvent utiliser des modèles différents tout en respectant le même contrat JSON.
- OpenCode comme harness (agents dans `.opencode/agents/`, configuration dans `opencode.json`).
- Scanners optionnels : Gitleaks, OSV-Scanner, Semgrep.

## Règles
- Ne jamais exécuter ni modifier le code des dépôts de `targets/` (pas de `npm install`, pas de scripts du dépôt).
- Ne jamais lire `node_modules/` ni `targets/`, sauf demande explicite.
- Ne jamais commiter de secret : `.env`, credentials, tokens, logs bruts, clones de `targets/`, `.venv/`.
- Expliquer en français chaque fichier modifié : ce qui a changé et pourquoi.
- Répondre toujours en français.
