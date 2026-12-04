# Vitrine security audit

**Session ID:** ses_dbf0af334ffeglyXFb0ZpRtjkX
**Created:** 04/12/2026 13:08:51
**Updated:** 04/12/2026 13:10:39

---

## User

Perform a complete security audit of targets/audit-01-vitrine.
Read knowledge/security.json.
Run Gitleaks using your authorized shell command.
Investigate and validate its findings independently.
Explore the repository for additional vulnerabilities not detected by Gitleaks,
including frontend vulnerabilities, insecure configurations and nginx configuration weaknesses.
Follow your investigation workflow and provide exact code evidence, verified references and concrete remediation.
Return only valid JSON with correctly escaped strings.
Do not modify or execute the target source code.

---

## Assistant

**Tool: read**

**Input:**
```json
{
  "path": "knowledge/security.json"
}
```

Read file knowledge/security.json, lines 1-241
1: 
2: [
3:   {
4:     "id": "CWE-79",
5:     "name": "Cross-Site Scripting",
6:     "indicators": [
7:       "innerHTML",
8:       "outerHTML",
9:       "document.write",
10:       "dangerouslySetInnerHTML",
11:       "Unescaped EJS output"
12:     ],
13:     "validation": [
14:       "Trace the origin of the input",
15:       "Check whether the input is attacker-controlled",
16:       "Check sanitization and output encoding"
17:     ],
18:     "remediation": "Use context-aware output encoding or safe DOM APIs.",
19:     "source": "https://cwe.mitre.org/data/definitions/79.html"
20:   },
21:   {
22:     "id": "CWE-89",
23:     "name": "SQL Injection",
24:     "indicators": [
25:       "SQL string concatenation",
26:       "SQL template literals",
27:       "Dynamic queries using request parameters"
28:     ],
29:     "validation": [
30:       "Trace input from req.body, req.query or req.params",
31:       "Check parameterized queries",
32:       "Check database API usage"
33:     ],
34:     "remediation": "Use parameterized queries and prepared statements.",
35:     "source": "https://cwe.mitre.org/data/definitions/89.html"
36:   },
37:   {
38:     "id": "CWE-798",
39:     "name": "Hardcoded Credentials",
40:     "indicators": [
41:       "Hardcoded passwords",
42:       "API keys",
43:       "Authentication tokens",
44:       "JWT signing secrets"
45:     ],
46:     "validation": [
47:       "Distinguish placeholders from credentials",
48:       "Determine how the value is used",
49:       "Do not assume public browser keys are unrestricted",
50:       "Never test or expose the credential"
51:     ],
52:     "remediation": "Use secure secret management and rotate exposed credentials when necessary.",
53:     "source": "https://cwe.mitre.org/data/definitions/798.html"
54:   },
55:   {
56:     "id": "CWE-78",
57:     "name": "OS Command Injection",
58:     "indicators": [
59:       "child_process.exec",
60:       "execSync",
61:       "spawn with shell enabled"
62:     ],
63:     "validation": [
64:       "Trace untrusted input into command arguments",
65:       "Check whether a shell interprets the input"
66:     ],
67:     "remediation": "Avoid shell execution and use validated arguments.",
68:     "source": "https://cwe.mitre.org/data/definitions/78.html"
69:   },
70:   {
71:     "id": "CWE-22",
72:     "name": "Path Traversal",
73:     "indicators": [
74:       "User-controlled file paths",
75:       "Dynamic fs.readFile paths",
76:       "Dynamic res.sendFile paths"
77:     ],
78:     "validation": [
79:       "Check path normalization",
80:       "Check containment within the allowed directory",
81:       "Check symbolic link handling"
82:     ],
83:     "remediation": "Restrict resolved paths to an approved directory.",
84:     "source": "https://cwe.mitre.org/data/definitions/22.html"
85:   },
86:   {
87:     "id": "CWE-862",
88:     "name": "Missing Authorization",
89:     "indicators": [
90:       "Sensitive routes without authorization",
91:       "Administrative endpoints",
92:       "Unrestricted resource modification"
93:     ],
94:     "validation": [
95:       "Inspect route-level and global middleware",
96:       "Check roles and permissions",
97:       "Identify the protected operation"
98:     ],
99:     "remediation": "Enforce server-side authorization for protected operations.",
100:     "source": "https://cwe.mitre.org/data/definitions/862.html"
101:   },
102:   {
103:     "id": "CWE-639",
104:     "name": "Authorization Bypass Through User-Controlled Key",
105:     "indicators": [
106:       "User-controlled resource identifiers",
107:       "Database lookups by req.params.id",
108:       "Updates or deletions using supplied IDs"
109:     ],
110:     "validation": [
111:       "Check resource ownership",
112:       "Check authorization before accessing the resource"
113:     ],
114:     "remediation": "Verify that the authenticated user is authorized to access each resource.",
115:     "source": "https://cwe.mitre.org/data/definitions/639.html"
116:   },
117:   {
118:     "id": "CWE-352",
119:     "name": "Cross-Site Request Forgery",
120:     "indicators": [
121:       "State-changing endpoints",
122:       "Cookie-based authentication",
123:       "Missing CSRF protections"
124:     ],
125:     "validation": [
126:       "Check authentication mechanism",
127:       "Check CSRF tokens and origin validation",
128:       "Check cookie SameSite configuration"
129:     ],
130:     "remediation": "Apply appropriate CSRF protection to state-changing operations.",
131:     "source": "https://cwe.mitre.org/data/definitions/352.html"
132:   },
133:   {
134:     "id": "CWE-942",
135:     "name": "Permissive Cross-domain Security Policy",
136:     "indicators": [
137:       "Wildcard CORS",
138:       "Reflected Origin headers",
139:       "Overly permissive allowed origins"
140:     ],
141:     "validation": [
142:       "Check credential handling",
143:       "Determine whether sensitive resources are exposed",
144:       "Distinguish public endpoints from private endpoints"
145:     ],
146:     "remediation": "Restrict cross-origin access according to application requirements.",
147:     "source": "https://cwe.mitre.org/data/definitions/942.html"
148:   },
149:   {
150:     "id": "CWE-20",
151:     "name": "Improper Input Validation",
152:     "indicators": [
153:       "Unvalidated request bodies",
154:       "Unchecked query parameters",
155:       "Missing type or range validation"
156:     ],
157:     "validation": [
158:       "Check validation middleware",
159:       "Identify a concrete security consequence",
160:       "Avoid duplicate findings for the same root cause"
161:     ],
162:     "remediation": "Validate untrusted input using explicit schemas and constraints.",
163:     "source": "https://cwe.mitre.org/data/definitions/20.html"
164:   },
165:   {
166:     "id": "CWE-916",
167:     "name": "Insufficient Password Hashing Effort",
168:     "indicators": [
169:       "Plain SHA256 for passwords",
170:       "MD5 password hashing",
171:       "SHA1 password hashing"
172:     ],
173:     "validation": [
174:       "Confirm that the value is a password",
175:       "Check salt and computational cost",
176:       "Distinguish password hashing from checksums"
177:     ],
178:     "remediation": "Use Argon2id, scrypt or an appropriately configured password hashing algorithm.",
179:     "source": "https://cwe.mitre.org/data/definitions/916.html"
180:   },
181:   {
182:     "id": "CWE-614",
183:     "name": "Sensitive Cookie Without Secure Attribute",
184:     "indicators": [
185:       "Session cookies without secure flag",
186:       "Insecure cookie configuration"
187:     ],
188:     "validation": [
189:       "Inspect session configuration",
190:       "Check production and HTTPS settings"
191:     ],
192:     "remediation": "Set Secure on sensitive cookies in HTTPS deployments.",
193:     "source": "https://cwe.mitre.org/data/definitions/614.html"
194:   },
195:   {
196:     "id": "CWE-598",
197:     "name": "Sensitive Information in Query Strings",
198:     "indicators": [
199:       "Sensitive data in URL parameters",
200:       "GET forms collecting personal data",
201:       "Tokens in query strings"
202:     ],
203:     "validation": [
204:       "Identify the sensitive information",
205:       "Check form submission behavior",
206:       "Check possible exposure through logs and browser history"
207:     ],
208:     "remediation": "Keep sensitive information out of URLs.",
209:     "source": "https://cwe.mitre.org/data/definitions/598.html"
210:   },
211:   {
212:     "id": "SRI",
213:     "name": "Missing Subresource Integrity",
214:     "indicators": [
215:       "External CDN scripts without integrity"
216:     ],
217:     "validation": [
218:       "Confirm the resource is externally hosted",
219:       "Check whether integrity verification is feasible",
220:       "Treat this as a conditional supply-chain risk"
221:     ],
222:     "remediation": "Use Subresource Integrity for applicable fixed external resources or vetted local copies.",
223:     "source": "https://developer.mozilla.org/en-US/docs/Web/Security/Subresource_Integrity"
224:   },
225:   {
226:     "id": "CWE-1395",
227:     "name": "Dependency on Vulnerable Third-Party Component",
228:     "indicators": [
229:       "Potentially vulnerable dependency versions",
230:       "Outdated packages"
231:     ],
232:     "validation": [
233:       "Identify exact versions from lockfiles",
234:       "Verify against OSV or another vulnerability database",
235:       "Never invent CVE identifiers",
236:       "Distinguish affected versions from actual exploitability"
237:     ],
238:     "remediation": "Update to a verified patched version.",
239:     "source": "https://cwe.mitre.org/data/definitions/1395.html"
240:   }
241: ]

---

## Assistant

**Tool: shell**

**Input:**
```json
{
  "command": "gitleaks dir targets/audit-01-vitrine --redact=100 --report-format json --report-path -"
}
```


    ○
    │╲
    │ ○
    ○ ░
    ░    gitleaks

[90m1:08PM[0m [32mINF[0m [1mscanned ~22971 bytes (22.97 KB) in 18.9ms[0m
[90m1:08PM[0m [33mWRN[0m [1mleaks found: 2[0m
[
 {
  "RuleID": "gcp-api-key",
  "Description": "Uncovered a GCP API key, which could lead to unauthorized access to Google Cloud services and data breaches.",
  "StartLine": 4,
  "EndLine": 4,
  "StartColumn": 20,
  "EndColumn": 59,
  "Match": "REDACTED\"",
  "Secret": "REDACTED",
  "File": "targets/audit-01-vitrine/js/config.js",
  "SymlinkFile": "",
  "Commit": "",
  "Entropy": 5.182838,
  "Author": "",
  "Email": "",
  "Date": "",
  "Message": "",
  "Tags": [],
  "Fingerprint": "targets/audit-01-vitrine/js/config.js:gcp-api-key:4"
 },
 {
  "RuleID": "generic-api-key",
  "Description": "Detected a Generic API Key, potentially exposing access to various services and sensitive operations.",
  "StartLine": 5,
  "EndLine": 5,
  "StartColumn": 4,
  "EndColumn": 106,
  "Match": "brevoApiKey: \"REDACTED\"",
  "Secret": "REDACTED",
  "File": "targets/audit-01-vitrine/js/config.js",
  "SymlinkFile": "",
  "Commit": "",
  "Entropy": 4.683149,
  "Author": "",
  "Email": "",
  "Date": "",
  "Message": "",
  "Tags": [],
  "Fingerprint": "targets/audit-01-vitrine/js/config.js:generic-api-key:5"
 }
]

Exit code: 1

**Tool: glob**

**Input:**
```json
{
  "path": "targets/audit-01-vitrine",
  "pattern": "**/*",
  "hidden": true
}
```

C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\README.md
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\package.json
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\nginx.conf
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\js\main.js
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\js\inscription.js
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\js\config.js
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\js\ancien-carrousel.js
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\js\admin.js
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\inscription.html
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\index.html
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\img\vague.svg
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\img\logo.png
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\img\galerie-4.png
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\img\galerie-3.png
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\img\galerie-2.png
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\img\galerie-1.png
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\galerie.html
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\css\style.css
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\contact.html
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\admin.html
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\.gitkeep
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\.gitattributes

---

## Assistant

**Tool: read**

**Input:**
```json
{
  "path": "targets/audit-01-vitrine/README.md"
}
```

Read file targets/audit-01-vitrine/README.md, lines 1-28
1: # Site du Club Omnisport des Tilleuls
2: 
3: Site vitrine du COT (Montreuil) : actualités, inscriptions en ligne, galerie photo, contact et espace bénévoles.
4: 
5: Projet pédagogique : ne pas déployer.
6: 
7: ## Pages
8: 
9: - `index.html` — accueil, actualités, prochains matchs
10: - `inscription.html` — formulaire d'inscription à la saison
11: - `galerie.html` — photos de la saison
12: - `contact.html` — coordonnées, plan, formulaire de contact
13: - `admin.html` — espace bénévoles
14: 
15: Les actualités, les scores et les inscriptions passent par l'API du club (`js/config.js`).
16: 
17: ## Lancer en local
18: 
19: ```
20: npm install
21: npm start
22: ```
23: 
24: Puis ouvrir http://localhost:8080.
25: 
26: ## Mise en production
27: 
28: Copier le dossier sur le serveur et utiliser `nginx.conf`.

**Tool: read**

**Input:**
```json
{
  "path": "targets/audit-01-vitrine/nginx.conf"
}
```

Read file targets/audit-01-vitrine/nginx.conf, lines 1-21
1: server {
2:     listen 80;
3:     server_name www.club-tilleuls.example;
4: 
5:     root /var/www/club-tilleuls;
6:     index index.html;
7: 
8:     server_tokens on;
9:     autoindex on;
10: 
11:     location / {
12:         add_header Access-Control-Allow-Origin *;
13:         try_files $uri $uri/ =404;
14:     }
15: 
16:     location /img/ {
17:         add_header Cache-Control "no-store";
18:     }
19: 
20:     gzip off;
21: }

**Tool: read**

**Input:**
```json
{
  "path": "targets/audit-01-vitrine/package.json"
}
```

Read file targets/audit-01-vitrine/package.json, lines 1-17
1: {
2:   "name": "site-club-tilleuls",
3:   "version": "1.4.0",
4:   "description": "Site du Club Omnisport des Tilleuls",
5:   "scripts": {
6:     "start": "http-server -p 8080 ."
7:   },
8:   "dependencies": {
9:     "bootstrap": "3.3.7",
10:     "jquery": "3.4.1",
11:     "lodash": "4.17.15",
12:     "moment": "2.29.1"
13:   },
14:   "devDependencies": {
15:     "http-server": "^14.1.1"
16:   }
17: }

**Tool: read**

**Input:**
```json
{
  "path": "targets/audit-01-vitrine/js/config.js"
}
```

Read file targets/audit-01-vitrine/js/config.js, lines 1-10
1: // Configuration du site
2: var CONFIG = {
3:   apiUrl: "http://api.club-tilleuls.example",
4:   googleMapsKey: "[REDACTED]",
5:   brevoApiKey: "[REDACTED]",
6:   analyticsId: "G-7Q2LMB4KZP",
7:   rafraichissementScores: 2000,
8:   categories: ["basket", "handball", "volley", "badminton", "vie-du-club"],
9:   motDePasseBenevoles: "Tilleuls93!",
10: };

**Tool: read**

**Input:**
```json
{
  "path": "targets/audit-01-vitrine/js/main.js"
}
```

Read file targets/audit-01-vitrine/js/main.js, lines 1-105
1: // Page d'accueil : menu, recherche, carrousel, actualités, scores en direct
2: 
3: moment.locale("fr");
4: 
5: var actualites = [];
6: var indexCarrousel = 0;
7: 
8: function basculerMenu() {
9:   document.getElementById("menu").classList.toggle("ouvert");
10: }
11: 
12: function formaterDate(dateIso) {
13:   var d = new Date(dateIso);
14:   var jours = ["dim.", "lun.", "mar.", "mer.", "jeu.", "ven.", "sam."];
15:   var mois = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."];
16:   return jours[d.getDay()] + " " + d.getDate() + " " + mois[d.getMonth()] + " " + d.getFullYear();
17: }
18: 
19: // Recherche : index.html?q=tournoi
20: function afficherRecherche() {
21:   var q = new URLSearchParams(location.search).get("q");
22:   if (!q) return;
23:   document.getElementById("champ-recherche").value = q;
24:   var trouvees = _.filter(actualites, function (a) {
25:     return a.titre.toLowerCase().indexOf(q.toLowerCase()) !== -1;
26:   });
27:   document.getElementById("resultat-recherche").innerHTML =
28:     trouvees.length + " résultat(s) pour <strong>" + q + "</strong>";
29: }
30: 
31: // Actualités : une requête par catégorie
32: function chargerActualites() {
33:   var promesses = CONFIG.categories.map(function (categorie) {
34:     return fetch(CONFIG.apiUrl + "/actualites")
35:       .then(function (r) { return r.json(); })
36:       .then(function (toutes) {
37:         return toutes.filter(function (a) { return a.categorie === categorie; });
38:       });
39:   });
40:   return Promise.all(promesses).then(function (parCategorie) {
41:     actualites = _.flatten(parCategorie);
42:     afficherActualites();
43:     afficherCarrousel();
44:     afficherRecherche();
45:   });
46: }
47: 
48: function afficherActualites() {
49:   var conteneur = document.getElementById("actualites");
50:   conteneur.textContent = "";
51:   _.sortBy(actualites, "date").reverse().forEach(function (a) {
52:     var article = document.createElement("article");
53:     var titre = document.createElement("h4");
54:     titre.textContent = a.titre;
55:     var date = document.createElement("p");
56:     date.textContent = moment(a.date).format("dddd D MMMM YYYY");
57:     var resume = document.createElement("p");
58:     resume.textContent = a.resume;
59:     article.append(titre, date, resume);
60:     conteneur.appendChild(article);
61:   });
62: }
63: 
64: function afficherCarrousel() {
65:   var a = actualites[indexCarrousel];
66:   if (!a) return;
67:   $("#carrousel-contenu").html(
68:     '<img src="' + a.image + '" alt="">' +
69:     "<p>" + a.titre + " — " + formaterDate(a.date) + "</p>"
70:   );
71: }
72: 
73: function carrouselPrecedent() {
74:   indexCarrousel = (indexCarrousel - 1 + actualites.length) % actualites.length;
75:   afficherCarrousel();
76: }
77: 
78: function carrouselSuivant() {
79:   indexCarrousel = (indexCarrousel + 1) % actualites.length;
80:   afficherCarrousel();
81: }
82: 
83: // Scores en direct
84: function rafraichirScores() {
85:   fetch(CONFIG.apiUrl + "/scores/direct")
86:     .then(function (r) { return r.json(); })
87:     .then(function (scores) {
88:       document.getElementById("scores-direct").textContent = scores
89:         .map(function (s) { return s.equipe + " " + s.score; })
90:         .join(" · ");
91:     })
92:     .catch(function () {});
93: }
94: 
95: // Animation des cartes au défilement
96: window.addEventListener("scroll", function () {
97:   document.querySelectorAll(".section-carte").forEach(function (carte) {
98:     var rect = carte.getBoundingClientRect();
99:     carte.style.opacity = rect.top < window.innerHeight ? 1 : 0.3;
100:   });
101: });
102: 
103: chargerActualites();
104: rafraichirScores();
105: setInterval(rafraichirScores, CONFIG.rafraichissementScores);

**Tool: read**

**Input:**
```json
{
  "path": "targets/audit-01-vitrine/js/inscription.js"
}
```

Read file targets/audit-01-vitrine/js/inscription.js, lines 1-40
1: // Formulaire d'inscription
2: 
3: function formaterDate(dateIso) {
4:   var d = new Date(dateIso);
5:   var jours = ["dim.", "lun.", "mar.", "mer.", "jeu.", "ven.", "sam."];
6:   var mois = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."];
7:   return jours[d.getDay()] + " " + d.getDate() + " " + mois[d.getMonth()] + " " + d.getFullYear();
8: }
9: 
10: $("#form-inscription").on("submit", function (e) {
11:   e.preventDefault();
12: 
13:   var donnees = new FormData(this);
14:   var manquant = false;
15:   $(".obligatoire").each(function () {
16:     if (!this.value) manquant = true;
17:   });
18:   if (manquant) {
19:     $(".obligatoire").css("border-color", "#d0021b");
20:     return;
21:   }
22: 
23:   console.log("Inscription :", Object.fromEntries(donnees));
24: 
25:   fetch(CONFIG.apiUrl + "/inscriptions", {
26:     method: "POST",
27:     body: donnees,
28:   })
29:     .then(function (r) {
30:       if (!r.ok) throw new Error(r.status);
31:       var naissance = moment(donnees.get("naissance"), "DD/MM/YYYY");
32:       $("#message-formulaire").text(
33:         "Merci ! Inscription enregistrée le " + formaterDate(new Date().toISOString()) +
34:         " (né·e le " + naissance.format("D MMMM YYYY") + ")."
35:       );
36:     })
37:     .catch(function () {
38:       $("#message-formulaire").text("Une erreur est survenue, réessayez plus tard.");
39:     });
40: });

**Tool: read**

**Input:**
```json
{
  "path": "targets/audit-01-vitrine/js/admin.js"
}
```

Read file targets/audit-01-vitrine/js/admin.js, lines 1-16
1: // Accès à l'espace bénévoles
2: 
3: document.getElementById("form-connexion").addEventListener("submit", function (e) {
4:   e.preventDefault();
5:   var saisie = document.getElementById("mot-de-passe").value;
6:   if (saisie === CONFIG.motDePasseBenevoles) {
7:     localStorage.setItem("benevole", "oui");
8:     document.getElementById("tableau-bord").hidden = false;
9:   } else {
10:     alert("Mot de passe incorrect");
11:   }
12: });
13: 
14: if (localStorage.getItem("benevole") === "oui") {
15:   document.getElementById("tableau-bord").hidden = false;
16: }

**Tool: read**

**Input:**
```json
{
  "path": "targets/audit-01-vitrine/js/ancien-carrousel.js"
}
```

Read file targets/audit-01-vitrine/js/ancien-carrousel.js, lines 1-38
1: // Carrousel de la saison 2022 (photos des équipes)
2: 
3: var CarrouselEquipes = (function () {
4:   var images = [];
5:   var courant = 0;
6:   var minuteur = null;
7: 
8:   function precharger(liste) {
9:     images = liste.map(function (src) {
10:       var img = new Image();
11:       img.src = src;
12:       return img;
13:     });
14:   }
15: 
16:   function afficher(conteneur) {
17:     if (!images.length) return;
18:     conteneur.innerHTML = "";
19:     conteneur.appendChild(images[courant]);
20:   }
21: 
22:   function demarrer(selecteur, liste, delai) {
23:     var conteneur = document.querySelector(selecteur);
24:     if (!conteneur) return;
25:     precharger(liste);
26:     afficher(conteneur);
27:     minuteur = setInterval(function () {
28:       courant = (courant + 1) % images.length;
29:       afficher(conteneur);
30:     }, delai || 4000);
31:   }
32: 
33:   function arreter() {
34:     clearInterval(minuteur);
35:   }
36: 
37:   return { demarrer: demarrer, arreter: arreter };
38: })();

---

## Assistant

**Tool: read**

**Input:**
```json
{
  "path": "targets/audit-01-vitrine/index.html"
}
```

Read file targets/audit-01-vitrine/index.html, lines 1-100
1: <!DOCTYPE html>
2: <html>
3: <head>
4:   <meta charset="utf-8">
5:   <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
6:   <title>COT — Club Omnisport des Tilleuls</title>
7:   <link rel="preconnect" href="https://fonts.googleapis.com">
8:   <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&display=swap">
9:   <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/css/bootstrap.css">
10:   <link rel="stylesheet" href="css/style.css">
11:   <script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js"></script>
12:   <script src="https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/js/bootstrap.js"></script>
13:   <script src="https://cdnjs.cloudflare.com/ajax/libs/lodash.js/4.17.15/lodash.js"></script>
14:   <script src="https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js"></script>
15: </head>
16: <body>
17:   <header class="entete">
18:     <a href="index.html"><img src="img/logo.png" class="logo"></a>
19:     <div class="burger" onclick="basculerMenu()">☰</div>
20:     <nav id="menu">
21:       <ul>
22:         <li><a href="index.html">Accueil</a></li>
23:         <li><a href="inscription.html">Inscriptions</a></li>
24:         <li><a href="galerie.html">Galerie</a></li>
25:         <li><a href="contact.html">Contact</a></li>
26:       </ul>
27:     </nav>
28:   </header>
29: 
30:   <section class="hero">
31:     <video src="https://media.club-tilleuls.example/video/presentation-saison-4k.mp4" autoplay loop muted playsinline></video>
32:     <div class="hero-texte">
33:       <h1>Bougez avec le COT</h1>
34:       <p>12 sections sportives, 900 licenciés, une seule famille.</p>
35:       <a href="inscription.html" class="btn-secondaire">Je m'inscris</a>
36:     </div>
37:   </section>
38: 
39:   <main class="container">
40:     <h1>Actualités du club</h1>
41: 
42:     <form id="recherche" class="recherche" role="search">
43:       <label for="champ-recherche">Rechercher une actualité</label>
44:       <input type="search" id="champ-recherche" name="q">
45:       <button type="submit">Rechercher</button>
46:     </form>
47:     <p id="resultat-recherche"></p>
48: 
49:     <div class="carrousel">
50:       <div class="fleche gauche" onclick="carrouselPrecedent()">‹</div>
51:       <div id="carrousel-contenu"></div>
52:       <div class="fleche droite" onclick="carrouselSuivant()">›</div>
53:     </div>
54: 
55:     <div id="actualites"></div>
56: 
57:     <h3>Prochains matchs</h3>
58:     <table class="matchs">
59:       <tr>
60:         <td><b>Date</b></td>
61:         <td><b>Section</b></td>
62:         <td><b>Adversaire</b></td>
63:         <td><b>Lieu</b></td>
64:       </tr>
65:       <tr><td>Sam. 7 déc.</td><td>Basket U15</td><td>AS Montreuil</td><td>Gymnase des Tilleuls</td></tr>
66:       <tr><td>Dim. 8 déc.</td><td>Handball seniors</td><td>US Ivry</td><td>Extérieur</td></tr>
67:       <tr><td>Sam. 14 déc.</td><td>Volley féminin</td><td>Paris Volley Club</td><td>Gymnase des Tilleuls</td></tr>
68:     </table>
69:     <p id="scores-direct" class="scores"></p>
70: 
71:     <h3>Nos sections</h3>
72:     <div class="sections">
73:       <div class="section-carte">
74:         <h5>Basket</h5>
75:         <p>De l'école de mini-basket aux seniors régionaux.</p>
76:         <a href="contact.html">En savoir plus</a>
77:       </div>
78:       <div class="section-carte">
79:         <h5>Handball</h5>
80:         <p>Quatre équipes engagées en championnat départemental.</p>
81:         <a href="contact.html">En savoir plus</a>
82:       </div>
83:       <div class="section-carte">
84:         <h5>Volley-ball</h5>
85:         <p>Loisir mixte le mardi, compétition le jeudi.</p>
86:         <a href="contact.html">En savoir plus</a>
87:       </div>
88:     </div>
89:   </main>
90: 
91:   <footer class="pied">
92:     <p>Club Omnisport des Tilleuls · 4 allée des Tilleuls, 93100 Montreuil</p>
93:     <p class="mentions">Association loi 1901 · <a href="admin.html">Espace bénévoles</a></p>
94:   </footer>
95: 
96:   <script src="js/config.js"></script>
97:   <script src="js/ancien-carrousel.js"></script>
98:   <script src="js/main.js"></script>
99: </body>
100: </html>

**Tool: read**

**Input:**
```json
{
  "path": "targets/audit-01-vitrine/admin.html"
}
```

Read file targets/audit-01-vitrine/admin.html, lines 1-29
1: <!DOCTYPE html>
2: <html lang="fr">
3: <head>
4:   <meta charset="utf-8">
5:   <meta name="viewport" content="width=device-width, initial-scale=1">
6:   <title>Espace bénévoles — COT</title>
7:   <link rel="stylesheet" href="css/style.css">
8: </head>
9: <body>
10:   <main class="container">
11:     <h1>Espace bénévoles</h1>
12: 
13:     <form id="form-connexion">
14:       <label for="mot-de-passe">Mot de passe</label>
15:       <input type="password" id="mot-de-passe">
16:       <button type="submit" class="btn-principal">Entrer</button>
17:     </form>
18: 
19:     <section id="tableau-bord" hidden>
20:       <h2>Inscriptions reçues</h2>
21:       <p><a href="https://api.club-tilleuls.example/export/inscriptions.csv">Télécharger le fichier des adhérents</a></p>
22:       <p><a href="https://api.club-tilleuls.example/export/certificats.zip">Télécharger les certificats médicaux</a></p>
23:     </section>
24:   </main>
25: 
26:   <script src="js/config.js"></script>
27:   <script src="js/admin.js"></script>
28: </body>
29: </html>

**Tool: read**

**Input:**
```json
{
  "path": "targets/audit-01-vitrine/contact.html"
}
```

Read file targets/audit-01-vitrine/contact.html, lines 1-52
1: <!DOCTYPE html>
2: <html lang="fr">
3: <head>
4:   <meta charset="utf-8">
5:   <meta name="viewport" content="width=device-width, initial-scale=1">
6:   <title>Contact — COT</title>
7:   <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&display=swap">
8:   <link rel="stylesheet" href="css/style.css">
9: </head>
10: <body>
11:   <header class="entete">
12:     <a href="index.html"><img src="img/logo.png" alt="Club Omnisport des Tilleuls, accueil" class="logo"></a>
13:     <nav id="menu">
14:       <ul>
15:         <li><a href="index.html">Accueil</a></li>
16:         <li><a href="inscription.html">Inscriptions</a></li>
17:         <li><a href="galerie.html">Galerie</a></li>
18:         <li><a href="contact.html" aria-current="page">Contact</a></li>
19:       </ul>
20:     </nav>
21:   </header>
22: 
23:   <main class="container">
24:     <h1>Nous contacter</h1>
25: 
26:     <div class="coordonnees">
27:       <p class="sr-only">Le gymnase est accessible aux personnes à mobilité réduite par l'entrée latérale.</p>
28:       <p>Secrétariat ouvert le mercredi de 14h à 19h.</p>
29:       <p>Téléphone : <a href="tel:+33148000000">01 48 00 00 00</a></p>
30:     </div>
31: 
32:     <iframe class="carte"
33:       src="https://www.google.com/maps/embed/v1/place?key=[REDACTED]&q=Montreuil"
34:       width="600" height="400"></iframe>
35: 
36:     <h2>Écrire au club</h2>
37:     <form id="form-contact" action="http://api.club-tilleuls.example/contact" method="post">
38:       <label for="contact-nom">Nom</label>
39:       <input type="text" id="contact-nom" name="nom">
40:       <label for="contact-email">E-mail</label>
41:       <input type="email" id="contact-email" name="email">
42:       <label for="contact-message">Message</label>
43:       <textarea id="contact-message" name="message" rows="5"></textarea>
44:       <button type="submit" class="btn-principal">Envoyer</button>
45:     </form>
46:   </main>
47: 
48:   <footer class="pied">
49:     <p>Club Omnisport des Tilleuls · 4 allée des Tilleuls, 93100 Montreuil</p>
50:   </footer>
51: </body>
52: </html>

**Tool: read**

**Input:**
```json
{
  "path": "targets/audit-01-vitrine/inscription.html"
}
```

Read file targets/audit-01-vitrine/inscription.html, lines 1-73
1: <!DOCTYPE html>
2: <html lang="en">
3: <head>
4:   <meta charset="utf-8">
5:   <meta name="viewport" content="width=device-width, initial-scale=1">
6:   <title>Inscriptions — COT</title>
7:   <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&display=swap">
8:   <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/css/bootstrap.css">
9:   <link rel="stylesheet" href="css/style.css">
10:   <script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js"></script>
11:   <script src="https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js"></script>
12: </head>
13: <body>
14:   <header class="entete">
15:     <a href="index.html"><img src="img/logo.png" alt="Club Omnisport des Tilleuls, accueil" class="logo"></a>
16:     <nav id="menu">
17:       <ul>
18:         <li><a href="index.html">Accueil</a></li>
19:         <li><a href="inscription.html" aria-current="page">Inscriptions</a></li>
20:         <li><a href="galerie.html">Galerie</a></li>
21:         <li><a href="contact.html">Contact</a></li>
22:       </ul>
23:     </nav>
24:   </header>
25: 
26:   <main class="container">
27:     <h1>Inscription saison 2025-2026</h1>
28:     <p>Les champs en <span class="rouge">rouge</span> sont obligatoires.</p>
29: 
30:     <form id="form-inscription">
31:       <fieldset>
32:         <legend>L'adhérent</legend>
33:         <input type="text" name="nom" placeholder="Nom" class="obligatoire">
34:         <input type="text" name="prenom" placeholder="Prénom" class="obligatoire">
35:         <input type="text" name="naissance" placeholder="Date de naissance (JJ/MM/AAAA)" class="obligatoire">
36:         <label for="section">Section</label>
37:         <select id="section" name="section">
38:           <option>Basket</option>
39:           <option>Handball</option>
40:           <option>Volley-ball</option>
41:           <option>Badminton</option>
42:         </select>
43:       </fieldset>
44: 
45:       <fieldset>
46:         <legend>Contact</legend>
47:         <input type="email" name="email" placeholder="E-mail" class="obligatoire">
48:         <input type="tel" name="telephone" placeholder="Téléphone">
49:         <input type="text" name="adresse" placeholder="Adresse postale">
50:       </fieldset>
51: 
52:       <fieldset>
53:         <legend>Santé</legend>
54:         <label for="certificat">Certificat médical (PDF)</label>
55:         <input type="file" id="certificat" name="certificat">
56:         <label for="allergies">Allergies ou traitement en cours</label>
57:         <textarea id="allergies" name="allergies" rows="3"></textarea>
58:       </fieldset>
59: 
60:       <input type="hidden" name="saison" value="2025-2026">
61:       <button type="submit" class="btn-principal">Envoyer mon inscription</button>
62:       <p id="message-formulaire"></p>
63:     </form>
64:   </main>
65: 
66:   <footer class="pied">
67:     <p>Club Omnisport des Tilleuls · 4 allée des Tilleuls, 93100 Montreuil</p>
68:   </footer>
69: 
70:   <script src="js/config.js"></script>
71:   <script src="js/inscription.js"></script>
72: </body>
73: </html>

**Tool: read**

**Input:**
```json
{
  "path": "targets/audit-01-vitrine/galerie.html"
}
```

Read file targets/audit-01-vitrine/galerie.html, lines 1-45
1: <!DOCTYPE html>
2: <html lang="fr">
3: <head>
4:   <meta charset="utf-8">
5:   <meta name="viewport" content="width=device-width, initial-scale=1">
6:   <title>Galerie — COT</title>
7:   <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&display=swap">
8:   <link rel="stylesheet" href="css/style.css">
9: </head>
10: <body>
11:   <header class="entete">
12:     <a href="index.html"><img src="img/logo.png" alt="Club Omnisport des Tilleuls, accueil" class="logo"></a>
13:     <nav id="menu">
14:       <ul>
15:         <li><a href="index.html">Accueil</a></li>
16:         <li><a href="inscription.html">Inscriptions</a></li>
17:         <li><a href="galerie.html" aria-current="page">Galerie</a></li>
18:         <li><a href="contact.html">Contact</a></li>
19:       </ul>
20:     </nav>
21:   </header>
22: 
23:   <main class="container">
24:     <h1>La saison en images</h1>
25:     <p>Retour sur les temps forts de la saison passée.</p>
26: 
27:     <div class="galerie">
28:       <img src="img/galerie-1.png">
29:       <img src="img/galerie-2.png">
30:       <img src="img/galerie-3.png">
31:       <img src="img/galerie-4.png">
32:     </div>
33: 
34:     <h2>Le tournoi des familles</h2>
35:     <p>Chaque mois de juin, parents et enfants s'affrontent dans un tournoi multisports
36:       qui se termine autour d'un grand pique-nique.</p>
37:     <img src="img/vague.svg" alt="" class="separateur">
38:     <a href="https://www.facebook.com/" target="_blank">Toutes les photos sur notre page Facebook</a>
39:   </main>
40: 
41:   <footer class="pied">
42:     <p>Club Omnisport des Tilleuls · 4 allée des Tilleuls, 93100 Montreuil</p>
43:   </footer>
44: </body>
45: </html>

**Tool: grep**

**Input:**
```json
{
  "path": "targets/audit-01-vitrine",
  "pattern": "brevo|googleMapsKey|analyticsId|https?://|@import|url\\(|integrity|Content-Security-Policy"
}
```

Found 25 matches
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\admin.html:
  Line 21:       <p><a href="https://api.club-tilleuls.example/export/inscriptions.csv">Télécharger le fichier des adhérents</a></p>

  Line 22:       <p><a href="https://api.club-tilleuls.example/export/certificats.zip">Télécharger les certificats médicaux</a></p>


C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\contact.html:
  Line 7:   <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&display=swap">

  Line 33:       src="https://www.google.com/maps/embed/v1/place?key=[REDACTED]&q=Montreuil"

  Line 37:     <form id="form-contact" action="http://api.club-tilleuls.example/contact" method="post">


C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\galerie.html:
  Line 7:   <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&display=swap">

  Line 38:     <a href="https://www.facebook.com/" target="_blank">Toutes les photos sur notre page Facebook</a>


C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\index.html:
  Line 7:   <link rel="preconnect" href="https://fonts.googleapis.com">

  Line 8:   <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&display=swap">

  Line 9:   <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/css/bootstrap.css">

  Line 11:   <script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js"></script>

  Line 12:   <script src="https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/js/bootstrap.js"></script>

  Line 13:   <script src="https://cdnjs.cloudflare.com/ajax/libs/lodash.js/4.17.15/lodash.js"></script>

  Line 14:   <script src="https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js"></script>

  Line 31:     <video src="https://media.club-tilleuls.example/video/presentation-saison-4k.mp4" autoplay loop muted playsinline></video>


C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\README.md:
  Line 24: Puis ouvrir http://localhost:8080.


C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\inscription.html:
  Line 7:   <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&display=swap">

  Line 8:   <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/css/bootstrap.css">

  Line 10:   <script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js"></script>

  Line 11:   <script src="https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js"></script>


C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\js\config.js:
  Line 3:   apiUrl: "http://api.club-tilleuls.example",

  Line 4:   googleMapsKey: "[REDACTED]",

  Line 5:   brevoApiKey: "[REDACTED]",

  Line 6:   analyticsId: "G-7Q2LMB4KZP",


C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\img\vague.svg:
  Line 1: <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 12" width="160" height="12"><path d="M0 6q10-6 20 0t20 0 20 0 20 0 20 0 20 0 20 0 20 0" fill="none" stroke="#1f6f43" stroke-width="2"/></svg>


---

## Assistant

**Tool: grep**

**Input:**
```json
{
  "path": "targets/audit-01-vitrine",
  "pattern": "@import|expression\\(|url\\(|scope=|cookie|credentials|Authorization|postMessage|eval\\(|\\.html\\(|innerHTML|sessionStorage|localStorage|on[a-z]+=|action="
}
```

Found 14 matches
C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\contact.html:
  Line 5:   <meta name="viewport" content="width=device-width, initial-scale=1">

  Line 37:     <form id="form-contact" action="http://api.club-tilleuls.example/contact" method="post">


C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\admin.html:
  Line 5:   <meta name="viewport" content="width=device-width, initial-scale=1">


C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\galerie.html:
  Line 5:   <meta name="viewport" content="width=device-width, initial-scale=1">


C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\inscription.html:
  Line 5:   <meta name="viewport" content="width=device-width, initial-scale=1">


C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\index.html:
  Line 5:   <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">

  Line 19:     <div class="burger" onclick="basculerMenu()">☰</div>

  Line 50:       <div class="fleche gauche" onclick="carrouselPrecedent()">‹</div>

  Line 52:       <div class="fleche droite" onclick="carrouselSuivant()">›</div>


C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\js\admin.js:
  Line 7:     localStorage.setItem("benevole", "oui");

  Line 14: if (localStorage.getItem("benevole") === "oui") {


C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\js\ancien-carrousel.js:
  Line 18:     conteneur.innerHTML = "";


C:\Users\amels\hackathon onePoint\targets\audit-01-vitrine\js\main.js:
  Line 27:   document.getElementById("resultat-recherche").innerHTML =

  Line 67:   $("#carrousel-contenu").html(


**Tool: read**

**Input:**
```json
{
  "path": "targets/audit-01-vitrine/.gitattributes"
}
```

Read file targets/audit-01-vitrine/.gitattributes, lines 1-2
1: * text=auto eol=lf
2: *.png binary

---

## Assistant

[
  {
    "axis": "security",
    "title": "Search query is rendered as HTML on the home page",
    "severity": "major",
    "confidence": "high",
    "status": "confirmed",
    "file": "js/main.js",
    "line_start": 21,
    "line_end": 28,
    "evidence": "  var q = new URLSearchParams(location.search).get(\"q\");\n  if (!q) return;\n  document.getElementById(\"champ-recherche\").value = q;\n  var trouvees = _.filter(actualites, function (a) {\n    return a.titre.toLowerCase().indexOf(q.toLowerCase()) !== -1;\n  });\n  document.getElementById(\"resultat-recherche\").innerHTML =\n    trouvees.length + \" résultat(s) pour <strong>\" + q + \"</strong>\";",
    "description": "The browser reads the caller-controlled q parameter from the URL and inserts it into innerHTML without escaping. Assigning q to the search field's value is safe, but that does not protect the separate HTML sink. js/main.js:40–45 calls this function after the news-loading and rendering steps complete, so a failed load can prevent the vulnerable code from running.",
    "impact": "When the home page finishes loading its news, a crafted link can cause attacker-controlled script to run in the site's origin.",
    "reference": {
      "id": "CWE-79",
      "url": "https://cwe.mitre.org/data/definitions/79.html"
    },
    "recommendation": "Build the result with text nodes and a strong element. Do not pass the query to an HTML parser.",
    "suggested_fix": "var resultat = document.getElementById(\"resultat-recherche\");\nvar terme = document.createElement(\"strong\");\nterme.textContent = q;\nresultat.replaceChildren(document.createTextNode(trouvees.length + \" résultat(s) pour \"), terme);"
  },
  {
    "axis": "security",
    "title": "Carousel renders API-supplied titles and image URLs as HTML",
    "severity": "major",
    "confidence": "high",
    "status": "confirmed",
    "file": "js/main.js",
    "line_start": 64,
    "line_end": 71,
    "evidence": "function afficherCarrousel() {\n  var a = actualites[indexCarrousel];\n  if (!a) return;\n  $(\"#carrousel-contenu\").html(\n    '<img src=\"' + a.image + '\" alt=\"\">' +\n    \"<p>\" + a.titre + \" — \" + formaterDate(a.date) + \"</p>\"\n  );\n}",
    "description": "js/main.js:32–44 reads news records from the API, filters by category, and passes those records to the carousel. The category filter does not validate or encode the title or image URL. The carousel interpolates those fields into HTML text and attribute contexts respectively. The regular news list uses textContent at js/main.js:48–61, but that protection does not apply to the carousel.",
    "impact": "Anyone able to influence a displayed news record can run script in the home page's origin. The repository does not show who can publish news. The HTTP API configuration also allows response tampering if deployed as shown.",
    "reference": {
      "id": "CWE-79",
      "url": "https://cwe.mitre.org/data/definitions/79.html"
    },
    "recommendation": "Construct DOM nodes directly, assign the title via textContent, and accept only HTTPS image URLs from explicitly approved origins. The example allows same-origin images only.",
    "suggested_fix": "var conteneur = document.getElementById(\"carrousel-contenu\");\nvar legende = document.createElement(\"p\");\nlegende.textContent = a.titre + \" — \" + formaterDate(a.date);\nconteneur.replaceChildren(legende);\nif (typeof a.image === \"string\" && a.image.trim()) {\n  try {\n    var url = new URL(a.image, location.href);\n    if (url.protocol === \"https:\" && url.origin === location.origin) {\n      var image = document.createElement(\"img\");\n      image.alt = \"\";\n      image.src = url.href;\n      conteneur.prepend(image);\n    }\n  } catch (e) {\n    // Ignore invalid image URLs and retain the caption.\n  }\n}"
  },
  {
    "axis": "security",
    "title": "Volunteer dashboard is gated by a public password and browser storage",
    "severity": "major",
    "confidence": "high",
    "status": "confirmed",
    "file": "js/admin.js",
    "line_start": 3,
    "line_end": 16,
    "evidence": "document.getElementById(\"form-connexion\").addEventListener(\"submit\", function (e) {\n  e.preventDefault();\n  var saisie = document.getElementById(\"mot-de-passe\").value;\n  if (saisie === CONFIG.motDePasseBenevoles) {\n    localStorage.setItem(\"benevole\", \"oui\");\n    document.getElementById(\"tableau-bord\").hidden = false;\n  } else {\n    alert(\"Mot de passe incorrect\");\n  }\n});\n\nif (localStorage.getItem(\"benevole\") === \"oui\") {\n  document.getElementById(\"tableau-bord\").hidden = false;\n}",
    "description": "The shared password is hardcoded in js/config.js:9 (`  motDePasseBenevoles: \"[REDACTED]\",`). The login changes only browser-controlled state and element visibility. admin.html:19–23 already sends both export links in the initial response, and nginx.conf:11–14 serves the page without an access check. The export endpoints belong to a separate API whose global and route-level authorization controls are not in the repository.",
    "impact": "The dashboard and its export links are visible without effective authentication. Access to the member CSV or medical-certificate archive is not established by this audit; that depends on whether the API independently authorizes each download.",
    "reference": {
      "id": "CWE-862",
      "url": "https://cwe.mitre.org/data/definitions/862.html"
    },
    "recommendation": "Remove the shared password and localStorage login gate. Authenticate volunteers on the server and require the volunteer role on every dashboard and export request. Use individual accounts and server-managed sessions, and rotate the exposed password wherever it was reused.",
    "suggested_fix": null
  },
  {
    "axis": "security",
    "title": "Site and form endpoints are configured for cleartext HTTP",
    "severity": "major",
    "confidence": "high",
    "status": "confirmed",
    "file": "js/config.js",
    "line_start": 3,
    "line_end": 3,
    "evidence": "  apiUrl: \"http://api.club-tilleuls.example\",",
    "description": "js/inscription.js:13 and 25–28 sends the collected FormData to this HTTP API, including contact details and the health fields and medical certificate defined in inscription.html:45–58. contact.html:37 independently posts names, email addresses, and messages to an HTTP endpoint. nginx.conf:1–6 configures only port 80 for the site, with no HTTPS redirect in the supplied server block. An external TLS proxy is not shown and would not by itself correct the frontend's HTTP API URLs.",
    "impact": "If deployed as written and the browser permits submission, a network intermediary can read or alter personal and medical data. If the site is served over HTTPS while the API references remain HTTP, browsers can block registration requests or warn on contact submission.",
    "reference": {
      "id": "CWE-319",
      "url": "https://cwe.mitre.org/data/definitions/319.html"
    },
    "recommendation": "Serve the site and API over HTTPS, redirect public HTTP site requests to HTTPS, and update both the shared API base and the contact form action. Enable HSTS once HTTPS is working on the intended hosts.",
    "suggested_fix": "In js/config.js: `  apiUrl: \"https://api.club-tilleuls.example\",`\nIn contact.html: `    <form id=\"form-contact\" action=\"https://api.club-tilleuls.example/contact\" method=\"post\">`"
  },
  {
    "axis": "security",
    "title": "Registration falls back to GET and puts personal fields in the URL",
    "severity": "major",
    "confidence": "high",
    "status": "confirmed",
    "file": "inscription.html",
    "line_start": 30,
    "line_end": 35,
    "evidence": "    <form id=\"form-inscription\">\n      <fieldset>\n        <legend>L'adhérent</legend>\n        <input type=\"text\" name=\"nom\" placeholder=\"Nom\" class=\"obligatoire\">\n        <input type=\"text\" name=\"prenom\" placeholder=\"Prénom\" class=\"obligatoire\">\n        <input type=\"text\" name=\"naissance\" placeholder=\"Date de naissance (JJ/MM/AAAA)\" class=\"obligatoire\">",
    "description": "The form has no method or action, so native submission is a GET to the current page. js/inscription.js:10–11 prevents this only after its jQuery-dependent handler attaches. If JavaScript is disabled or jQuery fails to load, the browser can serialize the named text fields, including the contact and health fields at inscription.html:45–57, into the URL. The actual medical file contents are not serialized into the query.",
    "impact": "The URL can expose personal details and health notes through browser history, request logs, and systems that record full URLs. Users may also believe they submitted a registration when no registration was sent.",
    "reference": {
      "id": "CWE-598",
      "url": "https://cwe.mitre.org/data/definitions/598.html"
    },
    "recommendation": "Set an explicit HTTPS POST action and multipart encoding. Ensure the API handles native form submissions as well as JavaScript submissions; have the enhanced handler use the form's configured action rather than a separate URL.",
    "suggested_fix": "<form id=\"form-inscription\" action=\"https://api.club-tilleuls.example/inscriptions\" method=\"post\" enctype=\"multipart/form-data\">"
  },
  {
    "axis": "security",
    "title": "Registration logs personal and health data to the browser console",
    "severity": "minor",
    "confidence": "high",
    "status": "confirmed",
    "file": "js/inscription.js",
    "line_start": 23,
    "line_end": 23,
    "evidence": "  console.log(\"Inscription :\", Object.fromEntries(donnees));",
    "description": "donnees is built from the full registration form at js/inscription.js:13. When the presence check passes, the console receives names, date of birth, contact information, health notes, and the uploaded File object before submission succeeds or fails.",
    "impact": "Anyone with access to the browser's console, or any tooling configured to capture console output, may see sensitive entries. The repository does not show remote console collection.",
    "reference": {
      "id": "CWE-532",
      "url": "https://cwe.mitre.org/data/definitions/532.html"
    },
    "recommendation": "Do not log form values, filenames, or File objects. If diagnostics are required, record only a non-sensitive event or outcome.",
    "suggested_fix": "Delete the console.log statement at js/inscription.js:23."
  },
  {
    "axis": "security",
    "title": "Brevo-shaped credential is present in public JavaScript",
    "severity": "major",
    "confidence": "medium",
    "status": "suspected",
    "file": "js/config.js",
    "line_start": 5,
    "line_end": 5,
    "evidence": "  brevoApiKey: \"[REDACTED]\",",
    "description": "Gitleaks flagged this value and a Google Maps key. Independent review confirmed that js/config.js is publicly loaded, including at index.html:96, and found no code that uses the Brevo value. In this educational repository it may be synthetic; no active credential or scope was verified. The other scanner hit matches the key used in the Maps Embed iframe at contact.html:32–34. Browser visibility is expected for that integration, and the repository does not establish that the key is unrestricted, so it is not a separate finding.",
    "impact": "If the Brevo value is active, anyone who obtains the script can use the credential within its assigned permissions, potentially to send unauthorized mail, consume quota, or access provider data.",
    "reference": {
      "id": "CWE-798",
      "url": "https://cwe.mitre.org/data/definitions/798.html"
    },
    "recommendation": "Delete the unused Brevo setting from browser assets. If the owner recognizes it as a real key, revoke or rotate it and review provider activity. Keep any future Brevo credential in server-side secret storage. Separately, verify in Google Cloud that the Maps key is restricted to the intended sites and Maps Embed API.",
    "suggested_fix": "Remove the brevoApiKey property from js/config.js."
  },
  {
    "axis": "security",
    "title": "Browser pages load library versions affected by published advisories",
    "severity": "minor",
    "confidence": "high",
    "status": "confirmed",
    "file": "index.html",
    "line_start": 11,
    "line_end": 14,
    "evidence": "  <script src=\"https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js\"></script>\n  <script src=\"https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/js/bootstrap.js\"></script>\n  <script src=\"https://cdnjs.cloudflare.com/ajax/libs/lodash.js/4.17.15/lodash.js\"></script>\n  <script src=\"https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js\"></script>",
    "description": "The actual browser imports pin jQuery 3.4.1 (CVE-2020-11022, fixed in 3.5.0), Bootstrap 3.3.7 (CVE-2019-8331, fixed for the 3.x line in 3.4.1), Lodash 4.17.15 (CVE-2020-8203, fixed in 4.17.19), and Moment 2.29.1 (CVE-2022-31129, fixed in 2.29.4). package.json:8–13 pins the same versions; inscription.html:10–11 also loads the affected jQuery and Moment versions. API-driven HTML insertion and date parsing are present in js/main.js:56 and 64–70. No use of the affected Bootstrap tooltip or popover templates, or of Lodash zipObjectDeep, was found.",
    "impact": "Affected code is shipped to browsers, but its presence is not proof that every advisory is exploitable here. The underlying unsafe carousel rendering is reported separately and is not fixed solely by upgrading jQuery.",
    "reference": {
      "id": "CWE-1395",
      "url": "https://cwe.mitre.org/data/definitions/1395.html"
    },
    "recommendation": "Remove the unused Bootstrap JavaScript, replace the small Lodash uses with native array methods, and upgrade or replace the remaining libraries. Update both the browser imports and package manifest; changing the manifest alone leaves the CDN imports unchanged. Commit a lockfile if npm is retained and verify the replacement versions against current advisories.",
    "suggested_fix": "Replace `_.filter(actualites, ...)` with `actualites.filter(...)` and `_.flatten(parCategorie)` with `parCategorie.flat()` before removing Lodash; replace the remaining `_.sortBy` call with a native sort of a copy."
  },
  {
    "axis": "security",
    "title": "Third-party scripts load without Subresource Integrity",
    "severity": "minor",
    "confidence": "high",
    "status": "confirmed",
    "file": "index.html",
    "line_start": 11,
    "line_end": 14,
    "evidence": "  <script src=\"https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js\"></script>\n  <script src=\"https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/js/bootstrap.js\"></script>\n  <script src=\"https://cdnjs.cloudflare.com/ajax/libs/lodash.js/4.17.15/lodash.js\"></script>\n  <script src=\"https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js\"></script>",
    "description": "These fixed-version CDN scripts lack integrity attributes. The same applies to the jQuery and Moment scripts on the registration page at inscription.html:10–11 and to the fixed Bootstrap stylesheets at index.html:9 and inscription.html:8. HTTPS authenticates the connection to the CDN but does not pin the expected bytes.",
    "impact": "If a CDN script is replaced upstream, it can run with the page's privileges. On the registration page, such a script could read personal or medical form data before submission. No CDN compromise was observed.",
    "reference": {
      "id": "SRI",
      "url": "https://developer.mozilla.org/en-US/docs/Web/Security/Subresource_Integrity"
    },
    "recommendation": "After removing or updating the affected libraries, self-host reviewed copies or add verified SHA-384 integrity values and crossorigin=\"anonymous\" to each retained fixed CDN resource. Generate the hashes from the exact vetted files rather than reusing hashes from a different build.",
    "suggested_fix": null
  },
  {
    "axis": "security",
    "title": "nginx enables directory listings and serves directly from the deployment directory",
    "severity": "minor",
    "confidence": "high",
    "status": "confirmed",
    "file": "nginx.conf",
    "line_start": 5,
    "line_end": 14,
    "evidence": "    root /var/www/club-tilleuls;\n    index index.html;\n\n    server_tokens on;\n    autoindex on;\n\n    location / {\n        add_header Access-Control-Allow-Origin *;\n        try_files $uri $uri/ =404;\n    }",
    "description": "autoindex is enabled for directories without an index file, including the image directory under the supplied configuration. README.md:26–28 instructs copying the folder to the server. If deployed that way, the generic static location also serves non-site files such as README.md, package.json, nginx.conf, and dotfiles that are copied into the document root. The wildcard CORS header allows other origins to read matching public responses, but the repository does not establish a separate credentialed CORS vulnerability.",
    "impact": "Visitors can enumerate assets and retrieve deployment metadata. Additional backups, configuration, or development files would also be exposed if copied into the document root; no such sensitive files were confirmed beyond the separately reported browser configuration.",
    "reference": {
      "id": "CWE-548",
      "url": "https://cwe.mitre.org/data/definitions/548.html"
    },
    "recommendation": "Build a public directory containing only intended static assets, point nginx at it, and disable autoindex. Keep the nginx config, manifests, documentation, and dotfiles out of the web root. Remove wildcard CORS unless a specific asset needs cross-origin access.",
    "suggested_fix": "root /var/www/club-tilleuls/public;\nautoindex off;\nlocation / {\n    try_files $uri $uri/ =404;\n}"
  },
  {
    "axis": "security",
    "title": "nginx is configured to disclose its version",
    "severity": "minor",
    "confidence": "high",
    "status": "confirmed",
    "file": "nginx.conf",
    "line_start": 8,
    "line_end": 8,
    "evidence": "    server_tokens on;",
    "description": "This directive enables nginx version disclosure in the Server header and nginx-generated error pages. An upstream proxy could override the header seen by clients, but no such configuration is supplied.",
    "impact": "Version disclosure makes the server easier to fingerprint. It does not show that the deployed nginx version is vulnerable.",
    "reference": {
      "id": "nginx server_tokens",
      "url": "https://nginx.org/en/docs/http/ngx_http_core_module.html#server_tokens"
    },
    "recommendation": "Disable version tokens on public responses and keep nginx patched. The directive hides the version, not necessarily the product name.",
    "suggested_fix": "server_tokens off;"
  },
  {
    "axis": "security",
    "title": "nginx supplies no Content Security Policy for the HTML pages",
    "severity": "minor",
    "confidence": "high",
    "status": "confirmed",
    "file": "nginx.conf",
    "line_start": 11,
    "line_end": 18,
    "evidence": "    location / {\n        add_header Access-Control-Allow-Origin *;\n        try_files $uri $uri/ =404;\n    }\n\n    location /img/ {\n        add_header Cache-Control \"no-store\";\n    }",
    "description": "The supplied nginx server block has no CSP header, and the HTML pages have no CSP meta policy. The home page also uses inline event handlers at index.html:19, 50, and 52. This is a missing layer of defense, not the cause of the two HTML-injection findings.",
    "impact": "As configured, browsers receive no site-defined restrictions on script execution or who may frame the HTML pages. An injection or compromised script therefore has fewer browser-enforced constraints.",
    "reference": {
      "id": "CSP",
      "url": "https://www.w3.org/TR/CSP3/"
    },
    "recommendation": "Fix the unsafe DOM sinks first, move the inline handlers to addEventListener, and serve vetted scripts, styles, and fonts locally. Check a policy in report-only mode before enforcing it. Place the enforcement header in the HTML-serving location and check nginx header inheritance in any other location that serves HTML.",
    "suggested_fix": "After those changes, add inside `location /`: `add_header Content-Security-Policy \"default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; connect-src 'self' https://api.club-tilleuls.example; form-action 'self' https://api.club-tilleuls.example; frame-src https://www.google.com; media-src 'self' https://media.club-tilleuls.example\" always;`"
  }
]
