// Fixture synthétique sécurité : CWE-1004 et CWE-614 (cookies). Résultat attendu en commentaire.
const session = require("express-session");

app.use(session({                                     // CWE-614 suspecté : pas de cookie.secure
  secret: process.env.SESSION_SECRET,
  resave: false,
  saveUninitialized: false,
}));

app.post("/connexion", (req, res) => {
  res.cookie("token", jeton);                         // CWE-1004 confirmé : ni httpOnly ni secure
  res.cookie("theme", "sombre");                      // valide : cookie non sensible
  res.cookie("sid", identifiant, {                    // valide : options complètes
    httpOnly: true,
    secure: true,
  });
  res.cookie("remember", jeton, { httpOnly: false }); // CWE-1004 confirmé : httpOnly désactivé
});
