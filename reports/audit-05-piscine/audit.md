# Rapport d'audit AuditAI : audit-05-piscine

- **Dépôt audité** : audit-05-piscine
- **Commit audité** : 27b258a3daf1f6840b40080934cf1983cc44e8e6
- **Date du rapport** : 2026-12-04T14:20:15+00:00
- **Modèle** : qwen3.5:4b (local, via Ollama)
- **Outils** : llm, python

Ce rapport est généré par le reporter Python à partir des seuls résultats validés : le modèle ne rédige aucune partie du rapport.

## Synthèse

**0 problème(s) confirmé(s)** et **6 suspecté(s)**. Chaque case donne : confirmés + suspectés.

| Sévérité | Sécurité | Accessibilité | Green IT | Total |
|---|---:|---:|---:|---:|
| Critique | 0 + 0 | 0 + 0 | 0 + 0 | 0 + 0 |
| Majeure | 0 + 0 | 0 + 0 | 0 + 2 | 0 + 2 |
| Mineure | 0 + 0 | 0 + 0 | 0 + 4 | 0 + 4 |

> **Attention** : erreur(s) pendant l'audit (Sécurité, Accessibilité). Des problèmes peuvent ne pas avoir été détectés : voir la section « Erreurs ».

## Couverture par axe

| Axe | Statut | Fichiers analysés | Confirmés | Suspectés | Erreurs |
|---|---|---:|---:|---:|---:|
| Sécurité | non lancé (erreur) | 0 | 0 | 0 | 1 |
| Accessibilité | non lancé (erreur) | 0 | 0 | 0 | 1 |
| Green IT | analysé | 11 | 0 | 6 | 0 |

## Problèmes confirmés (0)

Aucun problème confirmé sur les axes analysés.

## Problèmes suspectés (6)

### 1. Boucle de rafraîchissement inutiles

- **Axe** : Green IT · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : public/js/app.js, ligne 58
- **Détecté par** : llm
- **Description** : Le script effectue un appel réseau toutes les minutes pour une donnée statique.
- **Impact** : Génère des requêtes HTTP inutiles et consomme du bandeau passif inutilement.
- **Référence** : [RGESN-2024-requetes](https://ecoresponsable.numerique.gouv.fr/docs/2024/rgesn-mai2024/referentiel_general_ecoconception_des_services_numeriques_version_2024.pdf)
- **Correction recommandée** : Supprimer l'appel intervalle ou le remplacer par un chargement à la demande.

Preuve (secrets masqués) :

```js
setInterval(chargerAffluence, 60 * 1000);
```

### 2. Requête réseau répétée dans le routeur principal

- **Axe** : Green IT · **Sévérité** : Majeure · **Confiance** : haute
- **Emplacement** : src/routes/creneaux.js, lignes 9–18
- **Détecté par** : llm
- **Description** : Chaque appel à l'API / déclenche une nouvelle requête SQL vers la base de données.
- **Impact** : Augmentation significative du nombre d'appels réseau et de latence perçue par l'utilisateur.
- **Référence** : [RGESN-2024-requetes](https://ecoresponsable.numerique.gouv.fr/docs/2024/rgesn-mai2024/referentiel_general_ecoconception_des_services_numeriques_version_2024.pdf)
- **Correction recommandée** : Implémenter un cache côté serveur ou client pour les données statiques.

Preuve (secrets masqués) :

```js
router.get("/", function (req, res) { const colonne = TRI[req.query.tri] || "debut"; const page = Math.max(0, parseInt(req.query.page, 10) || 0); const creneaux = db.prepare(...).all(PAR_PAGE, page * PAR_PAGE);
```

### 3. Requête répétée au changement d'événement

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : public/js/app.js, lignes 55–57
- **Détecté par** : llm
- **Description** : La fonction est appelée à l'initialisation et lors de chaque changement d'événement.
- **Impact** : Double chargement potentiel des données si le changement survient après l'initialisation.
- **Référence** : [RGESN-2024-requetes](https://ecoresponsable.numerique.gouv.fr/docs/2024/rgesn-mai2024/referentiel_general_ecoconception_des_services_numeriques_version_2024.pdf)
- **Correction recommandée** : Utiliser un seul appel initial ou implémenter une logique de détection unique.

Preuve (secrets masqués) :

```js
document.getElementById("tri").addEventListener("change", chargerCreneaux); chargerAffluence(); chargerCreneaux();
```

### 4. Requête de base de données non optimisée

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : src/routes/auth.js, lignes 9–10
- **Détecté par** : llm
- **Description** : La requête sélectionne des colonnes non utilisées (id) qui pourraient être évitées pour réduire le volume de données transférées.
- **Impact** : Augmentation légère du coût de traitement et du réseau inutilement consommé.
- **Référence** : [RGESN-2024-poids-ressources](https://ecoresponsable.numerique.gouv.fr/docs/2024/rgesn-mai2024/referentiel_general_ecoconception_des_services_numeriques_version_2024.pdf)
- **Correction recommandée** : Supprimer la colonne 'id' si elle n'est pas strictement nécessaire dans cette logique spécifique.

Preuve (secrets masqués) :

```js
const parEmail = db.prepare("SELECT id, email, mot_de_passe FROM nageurs WHERE email = ?");
```

### 5. Absence de pagination sur la requête /affluence

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : haute
- **Emplacement** : src/routes/creneaux.js, lignes 20–24
- **Détecté par** : llm
- **Description** : La requête sélectionne des données globales sans limitation de nombre de lignes ni de condition de filtrage complexe.
- **Impact** : Risque de surcharge si la table contient un volume massif de données non indexé.
- **Référence** : [RGESN-2024-pagination](https://ecoresponsable.numerique.gouv.fr/docs/2024/rgesn-mai2024/referentiel_general_ecoconception_des_services_numeriques_version_2024.pdf)
- **Correction recommandée** : Ajouter une clause LIMIT ou optimiser l'indexation de la colonne id.

Preuve (secrets masqués) :

```js
const { presents, capacite } = db.prepare("SELECT presents, capacite FROM affluence WHERE id = 1").get();
```

### 6. Traitement coûteux dans la transaction de réservation

- **Axe** : Green IT · **Sévérité** : Mineure · **Confiance** : moyenne
- **Emplacement** : src/routes/creneaux.js, lignes 26–32
- **Détecté par** : llm
- **Description** : La transaction effectue un écriture dans la base de données à chaque réservation, ce qui est coûteux en ressources.
- **Impact** : Latence accrue lors des opérations critiques et consommation inutile de transactions si le nombre d'opérations est élevé.
- **Référence** : [RGESN-2024-poids-ressources](https://ecoresponsable.numerique.gouv.fr/docs/2024/rgesn-mai2024/referentiel_general_ecoconception_des_services_numeriques_version_2024.pdf)
- **Correction recommandée** : Vérifier si une mise en cache des créneaux ne permettrait pas de réduire les écritures fréquentes.

Preuve (secrets masqués) :

```js
const reserver = db.transaction(function (creneauId, nageurId) { const maj = db.prepare("UPDATE creneaux SET places_restantes = places_restantes - 1 WHERE id = ? AND places_restantes > 0").run(creneauId);
```

## Non-applicabilité

Les trois axes sont applicables à ce dépôt.

## Limites

### Général

- OpenCode non utilisé (trop lent) : appel direct à Ollama en local
- Validation des preuves non disponible : findings non vérifiés

## Erreurs

Une erreur n'est pas une absence de problème : un axe en erreur peut contenir des problèmes non détectés.

### Sécurité

- Axe Sécurité non lancé : aucun résultat transmis au reporter.

### Accessibilité

- Axe Accessibilité non lancé : aucun résultat transmis au reporter.

## Contrôle des preuves

Le validator n'a transmis aucune information sur les findings rejetés.

## Fichiers non analysés

Aucun fichier exclu de l'analyse n'a été signalé.
