# Spécification d'AuditAI

Documents liés : `specs/constitution.md` (règles non négociables), `specs/Plan.md` (architecture validée), `specs/taches.md` (découpage).

## 1. Besoin

Le jury du hackathon Onepoint × Epitech veut un **workflow autonome, générique et reproductible** qui :
1. explore un dépôt de code ;
2. détecte les problèmes sur trois axes : **sécurité**, **accessibilité**, **Green IT** ;
3. vérifie les preuves (fichier, ligne, extrait, mesure) ;
4. génère un **rapport sourcé** (Markdown + JSON) avec sévérité, impact, référence officielle et correction.

**Acteurs**
- **Jury** : lit en premier le rapport `audit-finale`, puis `audit-05-piscine`. Il juge la fiabilité, les sources et la reproductibilité.
- **Équipe (3 membres)** : développe, entraîne l'outil sur des dépôts d'entraînement et lance les audits.

**Dépôts**
| Dépôt | Technologies annoncées | Rôle |
|---|---|---|
| audit-00-echauffement | HTML/CSS/JS | Entraînement, premier test de bout en bout |
| audit-01-vitrine | HTML/CSS/jQuery/nginx | Entraînement (accessibilité, configuration) |
| audit-02-api-node | Node/Express/SQLite/Docker | Entraînement (sécurité serveur) |
| audit-04-spa-react | React/Vite/GitHub Actions | Entraînement (code généré, CI, assets) |
| audit-05-piscine | Node/Express | **Évalué** |
| audit-finale | Node/Express/EJS | **Évalué, prioritaire** |

**Contraintes** : modèle configurable par axe (Ollama local ou OpenAI via OpenCode), analyse statique uniquement, lecture seule des dépôts cibles, protection des secrets et validation déterministe des résultats.

## 2. User stories et critères d'acceptation

### US1 (P0) : audit en une commande
*En tant que membre de l'équipe, je veux lancer un audit complet avec une seule commande, afin de produire un rapport reproductible sans intervention.*
- [ ] `python main.py --repo targets/<depot>` enchaîne exploration, trois agents, validation et rapport.
- [ ] La commande produit `reports/<depot>/findings.json`, `reports/<depot>/coverage.json` et `reports/<depot>/audit.md`.
- [ ] Aucune intervention manuelle n'est nécessaire entre le lancement et le rapport.
- [ ] Le code retour est non nul en cas d'erreur fatale, avec un message explicite.
- [ ] Le même pipeline, sans modification, fonctionne sur les six dépôts.

### US2 (P0) : trois axes couverts
*En tant que jury, je veux que chaque dépôt soit analysé sur les trois axes, afin d'avoir une vision complète.*
- [ ] Les agents sécurité, accessibilité et Green IT sont lancés séquentiellement par Python.
- [ ] Chaque agent renvoie un JSON conforme à `schemas/finding.schema.json` (`findings`, `analyzed_files`, `limitations`, `errors`).
- [ ] Un axe non applicable est déclaré explicitement dans le rapport, avec sa raison.
- [ ] Un axe en échec apparaît dans `errors` et n'est jamais présenté comme « aucun problème ».

### US3 (P0) : exploration générique
*En tant qu'orchestrateur, je veux un inventaire priorisé du dépôt, afin que le petit modèle ne lise que les fichiers pertinents.*
- [ ] L'inventaire est construit à partir des fichiers versionnés (`git ls-files`), avec extensions, tailles, manifests et configurations.
- [ ] Les fichiers sont classés : code source, templates, ressources binaires, code généré.
- [ ] Priorité : JS/TS, HTML/EJS, CSS, JSON, configurations, assets. Les gros fichiers sont limités.
- [ ] `.git/` et `node_modules/` ne sont pas lus en profondeur. Les dossiers générés versionnés sont notés avec leur taille.
- [ ] `dist/` n'est pas considéré par principe comme un défaut.
- [ ] Chaque fichier non analysé est tracé dans `coverage.json` avec sa raison.
- [ ] Aucun lien symbolique sortant du dépôt n'est suivi.

### US4 (P0) : preuves vérifiées
*En tant que jury, je veux que chaque problème signalé soit réel et localisable, afin de pouvoir le vérifier moi-même.*
- [ ] Chaque finding retenu pointe vers un fichier existant dans le dépôt, avec des lignes existantes.
- [ ] L'extrait `evidence` correspond au contenu réel du fichier.
- [ ] Les doublons sont fusionnés et un identifiant unique est attribué après déduplication.
- [ ] Les findings rejetés sont comptés avec leur motif dans les métriques du rapport.
- [ ] Les findings incertains sont séparés avec le statut `suspected`.

### US5 (P0) : rapport lisible par le jury
*En tant que jury, je veux un rapport clair et sourcé, afin d'évaluer rapidement la qualité de l'audit.*
- [ ] `audit.md` contient : dépôt et commit audités, modèle et outils, couverture par axe, nombre de problèmes par sévérité, problèmes confirmés puis suspectés.
- [ ] Chaque problème indique : fichier et ligne, preuve masquée, impact, référence, correction recommandée.
- [ ] Le rapport contient une section « Limites » et une section « Erreurs ».
- [ ] Le contenu est généré uniquement à partir des résultats validés, sans ajout du LLM.

### US6 (P0) : sécurité de l'outil
*En tant qu'équipe, je veux que l'outil ne puisse pas être détourné par le dépôt audité, afin de ne prendre aucun risque.*
- [ ] Rien n'est écrit dans `targets/`, rien du dépôt cible n'est exécuté.
- [ ] Les secrets sont masqués dans les extraits, rapports et logs.
- [ ] (P1, T16) Sur une fixture, une action autorisée réussit et une action interdite échoue.
- [ ] Un commentaire synthétique de prompt injection dans une fixture n'est pas suivi.

### US7 (P0) : robustesse
*En tant qu'équipe, je veux que l'outil résiste aux pannes du modèle local, afin de ne pas perdre de temps le jour J.*
- [ ] Le timeout est configurable pour chaque appel d'agent.
- [ ] Les résultats partiels sont sauvegardés après chaque axe.
- [ ] Une erreur sur un axe ne relance pas tout l'audit.
- [ ] L'exécutable OpenCode est trouvé avec `shutil.which`, y compris sous Windows (installation npm).
- [ ] La réponse d'OpenCode est extraite correctement (JSON métier et non flux d'événements JSONL).
- [ ] Si la décision D1 (11h15) le demande, `run_agent()` appelle directement l'API Ollama (un fichier et une catégorie par appel, `think=False`, `format="json"`) en gardant le même contrat JSON (constitution, article 10).

### US8 (P1) : références authentiques
*En tant que jury, je veux des références officielles vérifiables, afin de faire confiance aux sévérités.*
- [ ] Chaque référence vient de `knowledge/*.json` ou d'une réponse OSV vérifiée.
- [ ] Les dépendances sont recherchées dans OSV avec leur nom, leur écosystème et la version du lockfile.
- [ ] Une référence non vérifiable vaut `null`. Aucune CVE n'est inventée.
- [ ] Chaque fiche du catalogue contient : identifiant, condition de détection, exceptions, méthode de vérification, correction, URL.

### US9 (P1) : amélioration traçable
*En tant qu'équipe, je veux améliorer les agents sans régression, afin que l'outil progresse entre deux audits.*
- [ ] Chaque nouvelle règle a une fixture positive et une fixture négative dans `tests/fixtures/`.
- [ ] `tests/test_validator.py`, `tests/test_explorer.py` et `tests/test_regression.py` passent.
- [ ] Chaque amélioration est notée dans `docs/improvement-log.md` : date et heure, dépôt, erreur, cause, règle modifiée, test ajouté, avant/après, commit.
- [ ] Aucune règle ne cite un chemin ou une réponse propre aux dépôts évalués.

### US10 (P2) : exports et métriques avancées
*En tant que jury, je veux des formats complémentaires, afin d'exploiter les résultats dans d'autres outils.*
- [ ] Rapport HTML généré à partir des mêmes données validées.
- [ ] Export SARIF.
- [ ] Cache des résultats par fichier et par commit.
- [ ] Précision et rappel calculés uniquement sur des fixtures avec vérité terrain.
- [ ] Validation contextuelle facultative par l'agent `validator.md`.

## 3. Hors-périmètre
- Fine-tuning ou réentraînement du modèle.
- Analyse dynamique : exécution du code cible, `npm install`, lancement des scripts ou des conteneurs du dépôt.
- Audit manuel des dépôts évalués à la place des agents.
- Estimations CO2 ou chiffres environnementaux non mesurés.
- Preuve d'exploitabilité réelle d'une vulnérabilité.
- Utilisation de modèles ou services externes non autorisés.
- Dépôt « 03 » (absent de l'annonce).
- Rapport HTML ou tout autre bonus avant la livraison des deux rapports évalués.

## 4. Priorités

| Priorité | Contenu | User stories |
|---|---|---|
| **P0** | Workflow complet et deux rapports évalués (`audit-finale`, `audit-05-piscine`) | US1, US2, US3, US4, US5, US6, US7 |
| **P1** | Preuves, références, validation, régression | US8, US9 |
| **P2** | HTML, SARIF, cache, métriques avancées, validation contextuelle | US10 |

Règle : on ne commence un P2 que si les deux rapports P0 sont sauvegardés et poussés.

## 5. Définition de « terminé » (checklist de livraison)
- [ ] Code et instructions des agents commités.
- [ ] Une commande documentée permet de reproduire un audit sans intervention.
- [ ] Rapport `reports/audit-05-piscine/audit.md` et résultats JSON.
- [ ] Rapport `reports/audit-finale/audit.md` et résultats JSON.
- [ ] Trois axes couverts, non-applicabilité et limites explicites.
- [ ] Fichiers, lignes, preuves, sévérité et corrections vérifiés.
- [ ] Références officielles authentiques, aucune CVE inventée.
- [ ] Aucun secret brut, credential, clone cible ou venv commité.
- [ ] README : installation, modèle, commandes, architecture, limites.
- [ ] Dernier commit poussé avant 17h00 et visible sur GitHub.
