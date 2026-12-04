// Fixture synthétique sécurité : CWE-916 (hachage des mots de passe). Résultat attendu en commentaire.
const crypto = require("crypto");
const bcrypt = require("bcrypt");

function hacher(motDePasse) {
  return crypto.createHash("md5").update(motDePasse).digest("hex");   // critique : MD5 sur mot de passe
}

async function inscrire(password) {
  return bcrypt.hash(password, 4);                                      // majeur : coût bcrypt 4
}

async function inscrireCorrect(password) {
  return bcrypt.hash(password, 12);                                     // valide : coût 12
}







// Plus de six lignes plus loin : aucun mot de passe autour.
function empreinteFichier(contenu) {
  return crypto.createHash("sha256").update(contenu).digest("hex");    // valide : somme de contrôle
}
