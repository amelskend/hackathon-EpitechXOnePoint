# Audit de audit-finale : security v6

Rapport provisoire : findings non vérifiés.

## [security] [critical] Évaluation de JavaScript fourni par un visiteur sur le serveur
- Fichier : routes/trajets.js, ligne 22
- Problème : Le paramètre HTTP filtre est évalué directement comme du JavaScript dans le processus Node.js. Le formulaire ne propose que deux filtres, mais le serveur n'en impose pas la liste. La route est publique (server.js:20–26) et l'évaluation intervient dès que la recherche retourne au moins une ligne.
- Correction : Supprimer eval et faire correspondre des identifiants de filtre à des prédicats définis côté serveur. Modifier les valeurs des options dans views/index.ejs:10–14 et refuser les identifiants inconnus.

## [security] [major] Injection SQL dans la recherche de trajets
- Fichier : routes/trajets.js, ligne 15
- Problème : La route publique concatène req.query.ville dans le texte de la requête exécutée par SQLite. Aucun paramètre lié ni contrôle intermédiaire ne maintient cette entrée dans le rôle de donnée.
- Correction : Exiger une chaîne de longueur bornée, remplacer l'expression dynamique par WHERE t.depart LIKE ? et passer [`%${ville}%`] comme tableau de paramètres à db.all. Échapper aussi les caractères génériques si la recherche doit être strictement littérale.

## [security] [major] Racine du projet servie publiquement comme répertoire statique
- Fichier : server.js, ligne 10
- Problème : Le middleware sert les fichiers ordinaires de la racine avant la gestion de session, sans contrôle d'accès. Le code serveur se trouve sous cette racine et, lors du démarrage depuis la racine décrit dans le README, db.js:3 y ouvre aussi le fichier SQLite. La constatation ne suppose pas que le middleware serve directement le fichier .env.
- Correction : Ne servir que public/ sous le préfixe /public déjà utilisé par les vues. Conserver la base et ses fichiers auxiliaires hors de tout répertoire servi.

## [security] [major] XSS stockée dans les commentaires de trajet
- Fichier : views/trajet.ejs, ligne 19
- Problème : La route publique insère req.body.texte sans nettoyage (routes/trajets.js:44–48), puis le relit pour la page de détail (routes/trajets.js:33–40). EJS affiche c.texte sans échappement dans le corps HTML.
- Correction : Afficher les commentaires comme du texte avec la syntaxe EJS échappée. Si du texte enrichi est nécessaire, utiliser un assainisseur HTML à liste d'autorisation.

## [security] [major] Modification du profil d'un autre membre sans contrôle de propriété
- Fichier : routes/compte.js, ligne 27
- Problème : Le middleware global de server.js:20–26 ne vérifie pas les droits sur le profil. Le gestionnaire exige une session, mais utilise directement l'identifiant du chemin pour sélectionner le profil à modifier, sans le comparer à l'identifiant du membre connecté.
- Correction : Refuser les identifiants qui ne correspondent pas au membre connecté. Utiliser uniquement l'identifiant de session dans la clause WHERE pour une mise à jour en libre-service.

## [security] [major] Secret de signature des sessions prédéfini dans le code
- Fichier : server.js, ligne 13
- Problème : Sans configuration externe, Express utilise un secret fixe livré dans le code. Le fichier .env:2 présent dans la copie locale contient la même valeur. Le secret est donc connu dans la configuration fournie, et pas seulement en cas d'absence de variable.
- Correction : Supprimer la valeur de secours, exiger un secret aléatoire d'au moins 32 octets fourni hors du dépôt et faire échouer le démarrage s'il manque. Remplacer la valeur fournie et invalider les sessions qui l'utilisaient.

## [security] [major] Mots de passe vérifiés avec SHA-1 rapide et non salé
- Fichier : routes/compte.js, ligne 7
- Problème : Le mot de passe reçu est haché par un seul appel SHA-1, sans sel ni facteur de coût, puis comparé directement au champ SQLite.
- Correction : Rechercher le membre par e-mail avec une requête paramétrée, puis vérifier son mot de passe avec Argon2id et un sel individuel. Remplacer les anciennes empreintes lors d'une connexion réussie ou imposer une réinitialisation si leur exposition est suspectée.

## [security] [major] Cookie de session dépourvu de Secure et de HttpOnly
- Fichier : server.js, ligne 17
- Problème : La configuration désactive explicitement les deux attributs sur le cookie qui référence la session authentifiée établie par routes/compte.js:11–18. Le démarrage documenté utilise HTTP et aucune configuration HTTPS de production n'est fournie.
- Correction : Imposer HTTPS dans tout environnement exposé, activer Secure et HttpOnly et définir SameSite explicitement. Derrière un proxy TLS, ne faire confiance qu'aux relais contrôlés. Réserver toute exception à une instance de développement locale isolée.

## [security] [minor] Absence de protection CSRF sur la connexion et les modifications de profil
- Fichier : routes/compte.js, ligne 11
- Problème : L'application accepte des formulaires encodés (server.js:11) sans vérifier leur provenance ni un jeton CSRF. La connexion crée une session après validation des identifiants (routes/compte.js:16–17) sans requérir de cookie préexistant. La modification de profil (routes/compte.js:27–33) n'a pas non plus de contrôle CSRF, mais requiert qu'un cookie authentifié accompagne la requête.
- Correction : Valider un jeton CSRF lié à la session, y compris sur le formulaire de connexion, et régénérer la session après authentification. Vérifier l'origine attendue et configurer SameSite en complément.

## [security] [minor] Tentatives de connexion non limitées par l'application
- Fichier : routes/compte.js, ligne 11
- Problème : Chaque requête atteint la vérification des identifiants. Le gestionnaire et les middlewares globaux de server.js n'imposent ni quota ni délai progressif. Une éventuelle protection externe n'a pas été vérifiée.
- Correction : Appliquer au point de connexion des limites combinant compte normalisé et adresse source, avec temporisation progressive et journalisation des échecs sans mots de passe. Éviter les blocages permanents déclenchables par un tiers.

## [security] [minor] Jetons de réinitialisation générés avec Math.random
- Fichier : routes/compte.js, ligne 21
- Problème : La route publique enregistre un jeton produit par un générateur non cryptographique, sans expiration visible dans le schéma (db.js:6–7). Aucune route de consommation du jeton ni aucun envoi de lien n'a été trouvé.
- Correction : Désactiver ce flux incomplet ou utiliser crypto.randomBytes(32), ne stocker qu'une empreinte avec expiration, limiter les demandes et invalider le jeton dès son premier usage.

## [security] [minor] Clé de géocodage fournie dans la configuration locale
- Fichier : .env, ligne 3
- Problème : La copie auditée contient une valeur employée comme clé par routes/trajets.js:8–11, et .gitignore:1 n'exclut que node_modules/. Le fournisseur configuré utilise un domaine réservé aux exemples. Ni la validité de la valeur auprès d'un service réel ni sa présence dans l'historique Git n'ont été vérifiées.
- Correction : Exclure les fichiers d'environnement privés, ne fournir qu'un modèle sans secret et injecter la clé depuis la configuration du déploiement. Remplacer toute clé réelle qui a été partagée.

## [security] [minor] Clé de géocodage placée dans la chaîne de requête
- Fichier : routes/trajets.js, ligne 8
- Problème : Axios place la clé et l'adresse de départ dans l'URL de la requête sortante. Il s'agit d'un appel serveur, pas d'une URL présentée au navigateur. La destination livrée est un domaine réservé aux exemples.
- Correction : Employer un en-tête d'authentification si le fournisseur le permet. Sinon, restreindre la clé côté fournisseur et masquer les paramètres sensibles dans les traces et messages d'erreur.

## [security] [major] La recherche publique dépend d'appels de géocodage non bornés
- Fichier : routes/trajets.js, ligne 25
- Problème : La recherche publique n'est pas paginée. Chaque résultat déclenche un appel réseau séquentiel sans délai maximal explicite (routes/trajets.js:8–12), alors que la vue n'utilise pas trajet.position. Un échec rejette le rappel asynchrone de SQLite sans être transmis à next(err).
- Correction : Supprimer l'appel de la recherche tant que les coordonnées ne sont pas utilisées. Paginer les résultats. Si le géocodage devient nécessaire, le mettre en cache, imposer un délai maximal et gérer explicitement les échecs.

## [security] [minor] Numéros de téléphone des conducteurs affichés sans authentification
- Fichier : views/index.ejs, ligne 28
- Problème : La page publique lit les numéros dans la table membres (routes/trajets.js:15–19) et les affiche pour chaque résultat sans vérifier la session. L'affichage public est établi ; aucun élément fourni ne permet de vérifier qu'il est autorisé ou consenti.
- Correction : Confirmer la politique de visibilité. Si les numéros sont réservés aux participants, ne pas les sélectionner dans la liste publique et les communiquer seulement après un contrôle d'accès côté serveur.

## [security] [minor] Ressources CDN chargées sans contrôle d'intégrité
- Fichier : views/partials/entete.ejs, ligne 7
- Problème : Le gabarit commun charge des ressources CDN à versions fixes sans attribut integrity. HTTPS protège la connexion au CDN, mais ne vérifie pas que les octets livrés correspondent à la version approuvée par le projet.
- Correction : Héberger des copies vérifiées localement ou ajouter des empreintes SRI calculées à partir des fichiers approuvés et l'attribut crossorigin="anonymous" sur les ressources CDN compatibles.

## Erreurs et limites

- Exécution impossible : python tools/security_tools.py all targets/audit-finale — aucun outil shell n'est disponible dans cette session.
- Exécution impossible : gitleaks dir targets/audit-finale --redact=100 --report-format json --report-path - — aucun outil shell n'est disponible dans cette session.
- Analyse statique en lecture seule : aucun code cible n'a été modifié, exécuté ou testé. Le README indique que le projet est pédagogique et ne doit pas être déployé. L'état d'une éventuelle instance, de son proxy et de ses protections externes n'a pas été vérifié.
- L'interface ne fournit pas de shell. Gitleaks, OSV, npm audit et le scanner de motifs Python n'ont pas produit de résultats pour cet audit. La recherche de secrets et la vérification des dépendances restent incomplètes.
- package.json déclare des versions directes exactes, mais aucun fichier de verrouillage n'a été trouvé. Les versions transitives résolues et les versions installées n'ont pas été établies ; aucune vulnérabilité de dépendance n'a été déclarée sans avis versionné vérifié.
- Les résultats n'établissent ni le suivi des secrets dans Git ni leur validité externe. Aucune valeur n'a été testée auprès d'un service et les valeurs sensibles ne figurent pas dans le rapport. L'historique Git et les images binaires n'ont pas été analysés.
