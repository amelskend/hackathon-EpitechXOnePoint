# Journal des améliorations

Une ligne par amélioration générique (specs/Plan.md §8, constitution article 8).
Aucune règle ne doit citer un chemin ni une réponse propre aux dépôts évalués.

| Date/heure | Dépôt d'entraînement | Erreur observée | Cause | Règle modifiée | Test ajouté | Résultat avant/après | Commit |
|---|---|---|---|---|---|---|---|
| 2026-12-04 14h45 | audit-01-vitrine | Champs marqués obligatoires par leur classe, sans `required` ni `aria-required`, non signalés | `check_fields` ne contrôlait que la présence d'une étiquette | WCAG 3.3.2 (`check_fields`, `required_marker`) : un champ dont class, id ou name contient « obligatoire », « required » ou « requis », sans `required` ni `aria-required="true"`, donne un constat mineur suspecté | `tests/test_accessibility.py` : 1 cas positif (`class="champ obligatoire"`), 2 négatifs (`required`, `aria-required="true"`) | Vitrine : 0 → 4 constats 3.3.2 « marqué obligatoire » ; aucun constat existant perdu (22 → 29 au total avec la ligne suivante) ; tests 28 → 39 passés | non commité |
| 2026-12-04 14h45 | audit-01-vitrine | Éléments cliquables dont le seul texte est un symbole (☰, ‹, ›) signalés seulement pour le clavier (2.1.1), pas pour leur nom | `check_names` ne signalait que les boutons au nom vide | WCAG 4.1.2 (`check_names`, `symbol_only_text`) : `button`, `a` ou élément `onclick` dont le texte restitué ne contient aucune lettre ni chiffre, sans `aria-label` ni `aria-labelledby`, donne un constat majeur confirmé « nom accessible non explicite » ; contenu EJS dynamique ignoré | `tests/test_accessibility.py` : 3 cas positifs (`button` ☰, `a` ›, `span onclick` ✕), 3 négatifs (`aria-label`, texte « › Page 2 », contenu `<%= %>`) | Vitrine : 0 → 3 constats « nom accessible non explicite » ; fixture 15 → 19 constats | non commité |

## Décisions

| Date/heure | Décision | Mesure qui la justifie |
|---|---|---|
| | D1 : OpenCode ou API Ollama directe | TODO (T00) : durée et qualité du JSON mesurées |
