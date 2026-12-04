# Audit de audit-finale : security v5

Rapport provisoire : findings non vérifiés.

## [security] [critical] Exécution de JavaScript côté serveur depuis le filtre de recherche
- Fichier : routes/trajets.js, ligne 22
- Problème : La route GET / est publique (routes/trajets.js:15, server.js:20-26). Dès que la requête SQL renvoie au moins un trajet, le serveur évalue directement le paramètre filtre. Les options proposées dans views/index.ejs:10-14 ne limitent pas les valeurs acceptées par le serveur.
- Correction : Supprimer eval. Envoyer un identifiant par option du formulaire et n’accepter côté serveur qu’une liste fermée de filtres implémentés par des fonctions locales. Rejeter les valeurs inconnues avec un statut 400.

## [security] [major] Injection SQL dans la recherche par ville
- Fichier : routes/trajets.js, ligne 15
- Problème : Le paramètre ville, fourni à une route publique, est concaténé au texte SQL avant l’appel à SQLite. Aucun paramètre lié ni contrôle du type ne protège cette requête. Les requêtes paramétrées des autres routes n’atténuent pas ce défaut.
- Correction : Vérifier que ville est une chaîne de longueur bornée et transmettre le motif LIKE en paramètre lié.

## [security] [major] XSS persistante dans les commentaires de trajet
- Fichier : views/trajet.ejs, ligne 22
- Problème : La publication publique stocke req.body.texte sans nettoyage (routes/trajets.js:44-49). La page de détail recharge les commentaires depuis SQLite (routes/trajets.js:33-40), puis EJS insère le texte comme HTML brut. Le paramétrage SQL ne protège pas le rendu HTML.
- Correction : Rendre les commentaires en texte échappé. Si du HTML enrichi est indispensable, appliquer un assainissement à liste blanche avant le rendu.

## [security] [major] Racine du projet servie publiquement comme répertoire statique
- Fichier : server.js, ligne 12
- Problème : Express sert tous les fichiers ordinaires de la racine du projet avant le middleware de session, sans restriction au dossier public. Cette configuration concerne les sources et les modèles. Le fichier SQLite est créé à un chemin relatif au répertoire courant (db.js:3) : il entre aussi dans la racine statique lorsque le processus démarre depuis le dossier du projet. La présence de .env ne suffit pas à démontrer son exposition HTTP, les fichiers cachés étant ignorés par défaut.
- Correction : Ne servir que le dossier public sous le préfixe /public afin de conserver les URL d’actifs existantes. Stocker la base dans un répertoire non servi et traiter toute exposition avérée de la base comme un incident.

## [security] [major] Modification du profil d’un autre membre sans contrôle de propriété
- Fichier : routes/compte.js, ligne 27
- Problème : La route vérifie la présence d’une session, puis utilise l’identifiant fourni dans l’URL pour choisir le membre à modifier. Le middleware global ne vérifie ni la propriété du profil ni un rôle (server.js:20-26).
- Correction : Vérifier que l’identifiant de l’URL correspond au membre authentifié, puis utiliser exclusivement l’identifiant issu de la session dans la requête SQL.

## [security] [major] Mots de passe vérifiés avec SHA-1 sans sel
- Fichier : routes/compte.js, ligne 7
- Problème : La connexion compare directement à la valeur stockée une empreinte SHA-1 du mot de passe seul, sans sel ni coût de calcul ajustable. La requête est paramétrée ; le défaut réside dans le stockage des mots de passe.
- Correction : Récupérer le membre par son adresse électronique, puis vérifier le mot de passe avec Argon2id ou scrypt et un sel aléatoire par compte. Migrer les empreintes existantes après une connexion réussie ou imposer une réinitialisation si la base a été exposée.

## [security] [major] Cookie de session sans attributs Secure ni HttpOnly
- Fichier : server.js, ligne 17
- Problème : Les deux attributs sont désactivés explicitement dans la configuration globale. Aucun réglage conditionnel lié à HTTPS ne les rétablit dans le dépôt.
- Correction : Activer HttpOnly et servir toute instance partagée en HTTPS avec Secure. Configurer précisément le proxy de confiance si celui-ci termine TLS. Définir SameSite explicitement, en complément des protections CSRF.

## [security] [minor] Secret de signature de session de secours codé en dur
- Fichier : server.js, ligne 14
- Problème : Une valeur fixe est utilisée dès que SESSION_SECRET est absent ou vide. Elle est intégrée à la source, que le middleware statique rend par ailleurs publique. L’activation de cette valeur dans un environnement réel n’a pas été vérifiée.
- Correction : Supprimer la valeur de secours, refuser de démarrer sans un secret aléatoire fourni par la configuration et invalider les sessions si le secret connu a été utilisé.

## [security] [minor] Absence de protection CSRF sur la connexion et la modification de profil
- Fichier : routes/compte.js, ligne 11
- Problème : La connexion crée une session à partir d’un formulaire POST sans contrôler l’origine ni exiger de jeton CSRF. La modification de profil exige une session, mais pas de preuve que la requête provient de l’application (routes/compte.js:27-34). Aucun contrôle global ne complète ces routes (server.js:10-26).
- Correction : Exiger un jeton CSRF lié à la session, y compris une session anonyme pour le formulaire de connexion. Vérifier également l’origine de confiance des requêtes POST, puis régénérer la session après authentification.

## [security] [minor] Aucune limitation des tentatives de connexion dans l’application
- Fichier : routes/compte.js, ligne 11
- Problème : Chaque POST déclenche une vérification d’identifiants. Ni le routeur ni les middlewares globaux (server.js:10-26) n’imposent de quota ou de délai progressif. Une éventuelle protection externe n’a pas été vérifiée.
- Correction : Limiter les échecs par compte et par origine réseau, appliquer des délais progressifs et surveiller les volumes anormaux. Éviter les verrouillages durables qu’un tiers pourrait déclencher contre un compte.

## [security] [major] Le géocodage externe peut bloquer la recherche ou laisser une erreur non gérée
- Fichier : routes/trajets.js, ligne 25
- Problème : Chaque recherche publique peut lancer un appel externe séquentiel par résultat, sans pagination. Le client Axios local ne fixe aucun délai (routes/trajets.js:8-13). Si l’appel échoue, le rejet sort du callback asynchrone SQLite sans être transmis à next(err). La position calculée n’est pas utilisée par le rendu de la liste ni par son script (views/index.ejs et public/js/carte.js).
- Correction : Supprimer le géocodage du rendu de la liste tant que son résultat n’y est pas utilisé, et paginer les résultats SQLite. Si le géocodage devient nécessaire, le mettre en cache, imposer un délai et prévoir un rendu dégradé en cas d’erreur.

## [security] [minor] Jetons de réinitialisation générés avec Math.random
- Fichier : routes/compte.js, ligne 21
- Problème : La route génère un jeton court avec un générateur non cryptographique, puis le stocke en clair. Le schéma ne prévoit pas d’expiration (db.js:6-7). Aucun envoi effectif ni endpoint validant ce jeton n’a été trouvé.
- Correction : Désactiver la route tant que le parcours n’est pas complet, ou générer les jetons avec crypto.randomBytes(32), ne stocker qu’une empreinte, imposer une expiration et les invalider après usage.

## [security] [minor] Numéros de téléphone visibles dans la liste publique des trajets
- Fichier : views/index.ejs, ligne 28
- Problème : La requête de l’accueil sélectionne le numéro du conducteur et le modèle l’affiche sans condition d’authentification (routes/trajets.js:15-19 et 29). L’affichage public est établi ; le dépôt ne permet pas de confirmer que les membres ont choisi cette visibilité ou qu’elle est requise par le service.
- Correction : Retirer le téléphone de la liste publique et de sa requête SQL, sauf choix explicite et documenté de publication. À défaut, ne communiquer ces coordonnées qu’aux membres autorisés ou utiliser une messagerie interne.

## [security] [minor] Ressources CDN chargées sans vérification d’intégrité
- Fichier : views/partials/entete.ejs, ligne 7
- Problème : Les URL du script Leaflet et des feuilles de style tierces ciblent des versions précises, mais le navigateur ne vérifie pas leur contenu par SRI. Le script est inclus dans l’en-tête partagé des pages.
- Correction : Héberger des copies vérifiées localement ou fournir des empreintes SRI vérifiées pour les ressources CDN fixes, avec l’attribut crossorigin adapté.

## Erreurs et limites

- La commande autorisée « python tools/security_tools.py all targets/audit-finale » n’a pas pu être lancée : aucun outil shell n’était disponible dans cette session.
- La commande Gitleaks autorisée avec masquage intégral n’a pas pu être lancée pour la même raison.
- Analyse statique en lecture seule : aucun code cible n’a été modifié ni exécuté. Les protections d’un éventuel déploiement, notamment TLS, proxy et quotas, n’ont pas été vérifiées.
- Gitleaks, OSV, npm audit et le scanner de motifs Python n’étaient pas accessibles via les outils de cette session. La revue statique ne remplace ni un scan de secrets ni la vérification des avis de sécurité des dépendances.
- Aucun fichier de verrouillage n’a été trouvé. package.json déclare des versions directes, mais les versions résolues, installées et transitives restent inconnues. Aucun avis de vulnérabilité n’est attribué sans vérification.
- Le fichier .env a été repéré, mais son contenu n’a pas été ouvert faute de lecture avec masquage en amont. L’historique Git et les ressources binaires n’ont pas fait l’objet d’un scan.
