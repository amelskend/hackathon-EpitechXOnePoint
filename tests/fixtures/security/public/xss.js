// Fixture synthétique sécurité : CWE-79 (insertion HTML). Résultat attendu en commentaire.
const params = new URLSearchParams(window.location.search);
const zone = document.getElementById("zone");
const liste = document.getElementById("liste");

zone.innerHTML = "<b>" + params.get("q") + "</b>";                // XSS confirmé : paramètre d'URL
liste.innerHTML = resultats.map((r) => `
  <li class="resultat">
    <strong>${r.nom}</strong> (${r.ville})
  </li>`).join("");                                                 // XSS suspecté : template multiligne

zone.innerHTML = "";                                                // valide : littéral vide
zone.innerHTML = `<p>Chargement…</p>`;                              // valide : template sans variable
liste.innerHTML = `<li>${escapeHtml(r.nom)}</li>`;                  // valide : valeur échappée
zone.textContent = r.nom;                                           // valide : textContent
if (zone.innerHTML == "") { zone.hidden = true; }                   // valide : comparaison
