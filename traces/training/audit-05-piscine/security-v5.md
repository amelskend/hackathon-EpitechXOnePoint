# Audit de audit-05-piscine : security v5

Rapport provisoire : findings non vérifiés.

## [security] [major] Un même compte peut réserver plusieurs fois le même créneau
- Fichier : src/routes/creneaux.js, ligne 26
- Problème : L'identité du nageur provient du jeton vérifié par le middleware de la route (l. 34–37). La transaction empêche le compteur de passer sous zéro, mais ne vérifie pas si ce nageur a déjà réservé le créneau. Le schéma d'initialisation ne comporte pas de contrainte d'unicité sur cette paire (`scripts/initialiser.js`, l. 7).
- Correction : Si une réservation par nageur et par créneau est la règle attendue, réconcilier les doublons existants et les compteurs avant de créer l'index unique. Laisser SQLite annuler la transaction entière lors d'un doublon, puis renvoyer un statut 409 hors de la transaction.

## [security] [minor] L'API accepte des réservations pour des créneaux déjà commencés
- Fichier : src/routes/creneaux.js, ligne 27
- Problème : La liste publique filtre les créneaux selon leur date de début (l. 13–15), mais la route de réservation ne vérifie que l'authentification et le type numérique de l'identifiant transmis (l. 34–37). La mise à jour impose une capacité positive, sans appliquer la règle temporelle.
- Correction : Inclure la condition temporelle dans la mise à jour atomique. Employer le même format de date et la même référence horaire pour l'affichage et la réservation, et distinguer un créneau fermé d'un créneau complet dans la réponse.

## [security] [major] Les jetons de réservation ne sont pas révocables individuellement
- Fichier : src/middleware/authentification.js, ligne 7
- Problème : Le jeton signé est un jeton porteur valable 30 jours (`src/routes/auth.js`, l. 20). Le middleware valide sa signature et son expiration, mais ne vérifie ni l'état du compte ni la révocation de la session. La réservation utilise directement l'identité signée (`src/routes/creneaux.js`, l. 30 et 34–37), et le schéma ne relie pas les réservations aux comptes par une clé étrangère (`scripts/initialiser.js`, l. 5–7).
- Correction : Réduire la durée des jetons d'accès, vérifier que le compte existe et reste autorisé à chaque action protégée, puis contrôler un état de session révocable côté serveur. Invalider les sessions lors d'une suppression de compte ou d'un incident.

## [security] [major] Le démarrage du serveur ne contrôle pas la robustesse de la clé JWT
- Fichier : src/server.js, ligne 9
- Problème : Le démarrage refuse uniquement l'absence de valeur. La même variable alimente la signature et la vérification HS256 (`src/routes/auth.js`, l. 20 ; `src/middleware/authentification.js`, l. 8). La qualité de la clé réellement déployée n'a pas été vérifiée.
- Correction : Générer au moins 32 octets aléatoires pour HS256, les injecter depuis un gestionnaire de secrets et refuser au démarrage les valeurs d'exemple ou les clés dont la taille décodée est insuffisante. Renouveler toute clé ayant servi avec une valeur faible ou publique.

## [security] [major] La procédure d'initialisation prévoit un compte de démonstration à mot de passe fixe
- Fichier : scripts/initialiser.js, ligne 1
- Problème : La procédure de démarrage documentée appelle l'initialisation (`README.md`, l. 12), qui prépare une insertion dans la table des comptes (l. 12 du script). La connexion interroge cette même table (`src/routes/auth.js`, l. 9 et 17–20). L'examen n'a pas établi que la valeur effectivement insérée correspond au mot de passe documenté, ni que le compte est actif dans un déploiement.
- Correction : Séparer la migration du schéma des données de démonstration. Interdire l'amorçage de comptes de test en production et retirer ou réinitialiser ceux déjà créés, en invalidant leurs sessions.

## [security] [minor] Le temps de réponse de la connexion dépend de l'existence du compte
- Fichier : src/routes/auth.js, ligne 17
- Problème : La réponse 401 est identique dans les deux cas, mais la comparaison bcrypt est effectuée uniquement si l'adresse figure en base. Le limiteur de la route (l. 8 et 11) réduit le nombre de mesures possibles sans supprimer cette différence de traitement. La distinction n'a pas été mesurée à distance.
- Correction : Exécuter une comparaison bcrypt pour chaque tentative syntaxiquement valide, avec un hachage factice de coût équivalent si aucun compte ne correspond. Conserver la réponse générique et le limiteur.

## [security] [minor] Le paramètre de tri peut provoquer une erreur SQL
- Fichier : src/routes/creneaux.js, ligne 9
- Problème : L'objet de tri (l. 6) hérite du prototype standard. La lecture par clé ne vérifie ni le type du paramètre ni que la propriété appartient à la liste autorisée. Une propriété héritée peut ainsi fournir une valeur qui n'est pas un nom de colonne valide. Cela confirme une erreur de validation, pas une injection SQL arbitraire : les choix métier correspondent à des colonnes fixes et les valeurs de pagination sont liées séparément.
- Correction : Accepter uniquement une chaîne qui correspond à une propriété propre de la table de tri, sinon utiliser explicitement le tri par défaut ou renvoyer une erreur 400.

## [security] [minor] La suppression des adresses après un an d'inactivité n'est pas démontrée
- Fichier : public/mentions.html, ligne 13
- Problème : La table des nageurs ne comporte pas de champ de dernière activité (`scripts/initialiser.js`, l. 5). Aucune mise à jour de cette information ni purge correspondante n'a été trouvée dans le code examiné. Une tâche d'exploitation externe pourrait toutefois assurer la suppression.
- Correction : Vérifier si une purge opérationnelle est déjà en place. Sinon, définir les événements qui comptent comme activité, enregistrer leur date et planifier une purge vérifiable des comptes inactifs, avec traitement des réservations associées et révocation des sessions.

## Erreurs et limites

- Impossible de lancer `python tools/security_tools.py all targets/audit-05-piscine` ou la commande Gitleaks autorisée : aucun outil d'exécution de commandes n'était disponible.
- Une recherche grep a échoué parce que le moteur ne prend pas en charge les assertions d'anticipation. Des recherches ciblées compatibles ont ensuite été effectuées.
- Audit statique en lecture seule : aucun code cible, test ou script du dépôt n'a été exécuté, et aucun identifiant n'a été testé. La configuration effective du proxy, de TLS et des tâches d'exploitation n'a pas été vérifiée.
- Gitleaks, OSV, npm audit et le scanner de motifs Python n'étaient pas accessibles depuis cette session. La recherche de secrets et de motifs a été partielle ; les affectations susceptibles de contenir des valeurs sensibles n'ont pas fait l'objet d'une vérification exhaustive.
- Aucun fichier de verrouillage n'a été trouvé. Les versions directes de package.json sont déclarées, non vérifiées comme installées ; les versions transitives et les avis applicables n'ont pas été vérifiés. Aucun résultat de vulnérabilité de dépendance n'est affirmé.
- Le commit exact de l'arbre examiné n'a pas été établi.
