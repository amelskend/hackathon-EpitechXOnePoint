# Audit de audit-05-piscine : security v6

Rapport provisoire : findings non vérifiés.

## [security] [major] Un compte peut réserver plusieurs fois le même créneau
- Fichier : src/routes/creneaux.js, ligne 26
- Problème : L'identité du nageur provient bien du JWT vérifié par le middleware de la route (lignes 34–37 et src/middleware/authentification.js:3–12). Toutefois, la transaction vérifie seulement qu'il reste des places. Le schéma de scripts/initialiser.js:7 n'impose aucune unicité au couple créneau–nageur. La transaction empêche un décompte partiel, mais n'interdit pas les réservations répétées.
- Correction : Après avoir dédupliqué les réservations existantes et réconcilié les places restantes, imposer l'unicité en SQLite. Convertir ce conflit précis en HTTP 409 après l'annulation de la transaction pour préserver le compteur.

## [security] [major] Le démarrage accepte une clé JWT non vide sans vérifier sa qualité
- Fichier : src/server.js, ligne 9
- Problème : Le contrôle de démarrage vérifie uniquement la présence de la clé. La même valeur sert à signer les JWT avec HS256 dans src/routes/auth.js:20 et à vérifier leur signature dans src/middleware/authentification.js:8. Le contrôle ne garantit pas que la clé a été générée avec suffisamment d'aléa. La qualité de la clé réellement utilisée n'a pas été vérifiée.
- Correction : Générer la clé avec un générateur cryptographique, utiliser au moins 32 octets aléatoires, la stocker dans un gestionnaire de secrets et refuser au démarrage une valeur absente, mal formée ou trop courte. Renouveler toute clé déjà utilisée dont la provenance ne peut pas être établie.

## [security] [minor] Les erreurs de décodage JSON peuvent journaliser des données de connexion
- Fichier : src/server.js, ligne 33
- Problème : Le parseur JSON global (src/server.js:19) traite le corps avant la route de connexion, qui attend un champ motDePasse (src/routes/auth.js:11–18). Lors d'une erreur de décodage, l'objet d'erreur du parseur Express peut contenir le corps reçu. Le gestionnaire journalise l'objet entier, même si sa réponse HTTP ne divulgue pas son contenu.
- Correction : Ne jamais journaliser l'objet d'erreur du parseur ni son message brut. Pour un JSON invalide, produire un événement fixe sans données de requête et renvoyer HTTP 400. Pour les autres erreurs, ne journaliser que des champs explicitement autorisés.

## [security] [minor] Un créneau passé reste réservable s'il lui reste des places
- Fichier : src/routes/creneaux.js, ligne 26
- Problème : La liste publique exclut les créneaux passés (src/routes/creneaux.js:12–15), mais la route d'écriture accepte un identifiant entier fourni par le client (lignes 34–37) et ne vérifie pas la date du créneau. Le middleware vérifie l'identité, pas l'éligibilité du créneau.
- Correction : Appliquer la règle temporelle dans la mise à jour SQL atomique, comme dans la liste publique. Adapter le message HTTP 409 pour couvrir les créneaux expirés autant que les créneaux complets.

## [security] [minor] Le script d'initialisation crée systématiquement un compte de démonstration
- Fichier : scripts/initialiser.js, ligne 12
- Problème : L'initialisation documentée dans README.md:9–13 ajoute le compte sans option explicite ni garde d'environnement. Le commentaire de scripts/initialiser.js:1 documente un mot de passe de démonstration, et src/routes/auth.js:17–21 utilise le même stockage pour authentifier les comptes et délivrer les JWT. La correspondance du mot de passe documenté avec le hachage n'a pas été vérifiée. Le README indique que ce projet pédagogique ne doit pas être déployé.
- Correction : Retirer la création du compte du script de schéma. Réserver les fixtures à un amorçage de test explicite, sur une base isolée. Supprimer le compte des instances partagées déjà initialisées.

## [security] [minor] Un jeton de réservation reste valide 30 jours et est lu depuis sessionStorage
- Fichier : src/routes/auth.js, ligne 20
- Problème : Le client lit le JWT depuis sessionStorage et l'envoie comme jeton porteur (public/js/app.js:39–49). Le middleware vérifie sa signature et son expiration, mais ne consulte ni état de session ni mécanisme de révocation individuel (src/middleware/authentification.js:3–12). La fermeture de l'onglet ne rend pas un jeton déjà copié invalide. Aucune XSS permettant de lire ce stockage n'a été confirmée.
- Correction : Réduire la durée des jetons d'accès. Si une connexion persistante est nécessaire, utiliser un renouvellement révocable côté serveur. Si l'authentification passe par un cookie, le rendre HttpOnly, Secure et SameSite et vérifier la protection CSRF des routes d'écriture.

## [security] [minor] Le paramètre de tri peut provoquer une erreur SQL sur une route publique
- Fichier : src/routes/creneaux.js, ligne 6
- Problème : La route est montée sans authentification dans src/server.js:29–31. La recherche du tri lit un objet JavaScript ordinaire sans vérifier que la propriété lui appartient. Une propriété héritée peut donc être retenue à la place d'un nom de colonne valide, ce qui fait échouer la préparation SQL. La vérification statique n'a pas établi que le client pouvait insérer du SQL arbitraire.
- Correction : Vérifier que le paramètre est une chaîne et correspond à une propriété propre de la liste des tris autorisés avant de construire la requête.

## [security] [minor] Le temps de réponse de la connexion diffère selon l'existence du compte
- Fichier : src/routes/auth.js, ligne 17
- Problème : Un compte absent et un mot de passe incorrect produisent le même statut et le même message, mais seul un compte existant déclenche la comparaison bcrypt. Le limiteur des lignes 8 et 11 réduit le nombre d'essais sans supprimer cette différence de traitement. La différence de latence observable n'a pas été mesurée.
- Correction : Effectuer une comparaison bcrypt même quand le compte n'existe pas, contre un hachage factice valide de coût comparable, généré une seule fois. Conserver la réponse uniforme et le limiteur existant.

## Erreurs et limites

- Impossible de lancer la commande autorisée « python tools/security_tools.py all targets/audit-05-piscine » ou Gitleaks séparément : aucun outil d'exécution de commandes n'était disponible dans cette session.
- Revue statique en lecture seule. Aucun code cible, test ou script du dépôt n'a été exécuté, et aucun fichier n'a été modifié. Les résultats décrivent le code, pas l'exposition d'une instance déployée.
- Gitleaks, OSV, npm audit et le scanner Python n'ont fourni aucun résultat dans cette session. La recherche de secrets et la vérification des avis de dépendances sont incomplètes ; l'historique Git n'a pas été audité.
- Aucun fichier de verrouillage n'a été trouvé. Les versions de package.json sont déclarées, non vérifiées comme résolues ou installées. Aucune vulnérabilité de dépendance n'a été attribuée sans confirmation liée à une version.
- Seules des lignes non sensibles de .env.example ont été consultées. Les valeurs d'environnement réelles, les identifiants de démonstration et la configuration éventuelle d'un proxy n'ont pas été vérifiés. Le serveur se lie à 127.0.0.1 et le README déconseille le déploiement.
