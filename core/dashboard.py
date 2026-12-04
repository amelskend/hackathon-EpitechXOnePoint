"""Tableau de bord HTML d'un audit (reports/<depot>/dashboard.html).

Généré par le reporter à partir des mêmes données que audit.md (findings validés et masqués,
fiches des catalogues knowledge/). Aucun appel au modèle.

Un seul fichier autonome : CSS et un peu de JavaScript en ligne, sans CDN, police ni image
externe (cohérent avec l'axe Green IT), utilisable hors ligne.

Accessible (cohérent avec l'axe accessibilité) : lang="fr", titres hiérarchisés (h1 > h2 > h3),
contrastes AA, navigation au clavier (éléments natifs : select, details/summary, liens), focus
visible, sévérité toujours écrite en toutes lettres à côté de sa couleur, sans JavaScript
tout reste lisible. Tout texte venant du dépôt audité est échappé (html.escape).
"""

from __future__ import annotations

import html
import re

AXES = ("security", "accessibility", "green-it")
AXIS_LABELS = {"security": "Sécurité", "accessibility": "Accessibilité", "green-it": "Green IT"}
SEVERITIES = ("critical", "major", "minor")
SEVERITY_LABELS = {"critical": "Critique", "major": "Majeure", "minor": "Mineure"}
SEVERITY_PLURAL = {"critical": "Critiques", "major": "Majeures", "minor": "Mineures"}
STATUS_FR = {"confirmed": "confirmé", "suspected": "suspecté"}
CONFIDENCE_FR = {"high": "haute", "medium": "moyenne", "low": "faible"}
HORIZONS = (("now", "Tout de suite", "critiques, et majeures à effort faible"),
            ("week", "Cette semaine", "autres majeures"),
            ("later", "Plus tard", "mineures"))


def e(value) -> str:
    """Échappe une valeur pour le HTML (contenu et attributs)."""
    return html.escape("" if value is None else str(value), quote=True)


def badge(severity: str) -> str:
    """Pastille de couleur + libellé écrit : la couleur ne porte jamais seule l'information."""
    return (f'<span class="sev sev-{e(severity)}"><span class="dot" aria-hidden="true"></span>'
            f'{e(SEVERITY_LABELS.get(severity, severity))}</span>')


def link(reference) -> str:
    if not isinstance(reference, dict) or not reference.get("id"):
        return "aucune référence vérifiée"
    url = str(reference.get("url") or "")
    if re.fullmatch(r"https://[^\s\"'<>]+", url):
        return f'<a href="{e(url)}" rel="noopener noreferrer">{e(reference["id"])}</a>'
    return e(reference["id"])


def location(f: dict) -> str:
    debut, fin = f.get("line_start"), f.get("line_end")
    if debut is None:
        return f"{e(f.get('file'))} (fichier entier)"
    if fin is not None and fin != debut:
        return f"{e(f.get('file'))}:{debut}–{fin}"
    return f"{e(f.get('file'))}:{debut}"


CSS = """
:root { color-scheme: light dark;
  --page: #f6f6f6; --surface: #ffffff; --ink: #191919; --ink-2: #555555; --line: #dedede;
  --critical: #dc3c3d; --major: #f18a59; --minor: #fbb315; --link: #1757ac; --code: #f3f3f3; }
@media (prefers-color-scheme: dark) {
  :root { --page: #0b0b0b; --surface: #191919; --ink: #efefef; --ink-2: #b0b0b0; --line: #353535;
          --link: #9dc8f7; --code: #222222; } }
* { box-sizing: border-box; }
body { margin: 0; background: var(--page); color: var(--ink);
       font: 15px/1.55 system-ui, -apple-system, "Segoe UI", sans-serif; }
.wrap { max-width: 1180px; margin: 0 auto; padding: 20px 24px 40px; }
a { color: var(--link); }
:focus-visible { outline: 3px solid var(--link); outline-offset: 2px; border-radius: 4px; }
.skip { position: absolute; left: -9999px; }
.skip:focus { left: 12px; top: 12px; background: var(--surface); padding: 8px 12px; z-index: 1; }
h1 { font-size: 25px; margin: 0 0 4px; }
h2 { font-size: 19px; margin: 0 0 12px; }
h3 { font-size: 16px; margin: 0 0 8px; }
.meta { color: var(--ink-2); margin: 2px 0; }
.meta code { color: var(--ink); }
.resume { margin: 12px 0 0; padding-left: 20px; }
section { background: var(--surface); border: 1px solid var(--line); border-radius: 10px;
          padding: 18px 20px; margin-top: 16px; }
.cards { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; }
@media (max-width: 700px) { .cards { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
.card { border: 1px solid var(--line); border-left-width: 6px; border-radius: 10px; padding: 10px 14px; }
.card .k { color: var(--ink-2); font-size: 14px; display: flex; gap: 6px; align-items: center; }
.card .v { font-size: 34px; font-weight: 700; line-height: 1.15; }
.card-critical { border-left-color: var(--critical); } .card-major { border-left-color: var(--major); }
.card-minor { border-left-color: var(--minor); }
.sev { display: inline-flex; align-items: center; gap: 6px; font-weight: 600; white-space: nowrap; }
.dot { width: 11px; height: 11px; border-radius: 3px; display: inline-block; background: var(--line); }
.sev-critical .dot { background: var(--critical); } .sev-major .dot { background: var(--major); }
.sev-minor .dot { background: var(--minor); }
table { border-collapse: collapse; width: 100%; font-size: 14px; }
caption { text-align: left; color: var(--ink-2); padding-bottom: 6px; }
th, td { text-align: left; padding: 7px 8px; border-bottom: 1px solid var(--line); vertical-align: top; }
th { font-weight: 600; } td.n, th.n { text-align: right; font-variant-numeric: tabular-nums; }
ol.top { margin: 0; padding-left: 22px; } ol.top li { margin: 6px 0; }
.small { color: var(--ink-2); font-size: 14px; }
.plan { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; }
@media (max-width: 900px) { .plan { grid-template-columns: 1fr; } }
.col { border: 1px solid var(--line); border-radius: 10px; padding: 12px; }
.col ul { list-style: none; margin: 0; padding: 0; }
.col li { border-top: 1px solid var(--line); padding: 8px 0; }
.col li:first-child { border-top: 0; }
.filters { display: flex; gap: 16px; flex-wrap: wrap; align-items: end; margin-bottom: 8px; }
.filters label { display: flex; flex-direction: column; font-size: 14px; color: var(--ink-2); gap: 2px; }
select { font: inherit; color: var(--ink); background: var(--surface); border: 1px solid #767676;
         border-radius: 6px; padding: 5px 8px; min-width: 170px; }
details.f { border: 1px solid var(--line); border-radius: 10px; margin: 8px 0; }
details.f > summary { cursor: pointer; padding: 10px 12px; display: flex; gap: 10px; flex-wrap: wrap;
                      align-items: baseline; }
details.f[open] > summary { border-bottom: 1px solid var(--line); }
.fiche { padding: 10px 14px 14px; }
.fiche dl { display: grid; grid-template-columns: 190px minmax(0, 1fr); gap: 8px 14px; margin: 0; }
@media (max-width: 700px) { .fiche dl { grid-template-columns: 1fr; } }
.fiche dt { font-weight: 600; } .fiche dd { margin: 0; }
.fiche ol { margin: 0; padding-left: 20px; }
pre { background: var(--code); border: 1px solid var(--line); border-radius: 6px; padding: 8px 10px; margin: 6px 0;
      font-size: 13px; white-space: pre-wrap; word-break: break-word; }
.lbl { font-size: 13px; color: var(--ink-2); margin-top: 6px; }
[hidden] { display: none !important; }
@media print { .filters, .skip { display: none; } details.f { break-inside: avoid; } }
"""

FILTER_JS = """
(function () {
  var selects = document.querySelectorAll('select[data-filter]');
  var items = document.querySelectorAll('#constats details.f');
  var compteur = document.getElementById('compteur');
  function appliquer() {
    var visibles = 0;
    items.forEach(function (item) {
      var ok = Array.prototype.every.call(selects, function (s) {
        return !s.value || item.getAttribute('data-' + s.getAttribute('data-filter')) === s.value;
      });
      item.hidden = !ok;
      if (ok) { visibles++; }
    });
    compteur.textContent = visibles + ' constat(s) affiché(s) sur ' + items.length + '.';
  }
  selects.forEach(function (s) { s.addEventListener('change', appliquer); });
  appliquer();
})();
"""


def fiche_html(f: dict, fiche: dict) -> str:
    """Fiche complète d'un constat (mêmes rubriques que audit.md)."""
    pourquoi = e(fiche["pourquoi"])
    if fiche.get("impact") and fiche["impact"] != fiche["pourquoi"]:
        pourquoi += f" <span class=\"small\">Conséquence : {e(fiche['impact'])}</span>"
    corriger = "<ol>" + "".join(f"<li>{e(x)}</li>" for x in fiche["etapes"]) + "</ol>"
    if fiche.get("avant") and fiche.get("apres"):
        corriger += (f'<p class="lbl">Avant</p><pre>{e(fiche["avant"])}</pre>'
                     f'<p class="lbl">Après</p><pre>{e(fiche["apres"])}</pre>')
    if f.get("suggested_fix"):
        corriger += f'<p class="lbl">Correction proposée pour ce constat</p><pre>{e(f["suggested_fix"])}</pre>'
    return (f'<div class="fiche"><dl>'
            f'<dt>Problème</dt><dd>{e(f.get("description"))}</dd>'
            f'<dt>Pourquoi c\'est important</dt><dd>{pourquoi}</dd>'
            f'<dt>Qui est touché</dt><dd>{e(fiche["qui"])}</dd>'
            f'<dt>Où</dt><dd>{location(f)}<pre>{e(f.get("evidence"))}</pre></dd>'
            f'<dt>Comment corriger</dt><dd>{corriger}</dd>'
            f'<dt>Référence</dt><dd>{link(f.get("reference"))}</dd>'
            f'<dt>Effort</dt><dd>{e(fiche["effort"])}</dd>'
            f'<dt>Statut</dt><dd>{e(STATUS_FR.get(f.get("status"), f.get("status")))} '
            f'(confiance {e(CONFIDENCE_FR.get(f.get("confidence"), f.get("confidence")))}, détecté par '
            f'{e(", ".join(map(str, f.get("detected_by") or [])))})</dd>'
            f'</dl></div>')


def build_dashboard(meta: dict, findings: list, fiches: list, counts: dict, risk: dict, plan: list,
                    resume: list) -> str:
    """Construit le HTML complet : en-tête, 4 cartes, axe × sévérité, top 5, plan en 3 colonnes, constats."""
    total = len(findings)
    par_sev = {s: sum(f.get("severity") == s for f in findings) for s in SEVERITIES}

    h = ['<!DOCTYPE html>', '<html lang="fr">', '<head>', '<meta charset="utf-8">',
         '<meta name="viewport" content="width=device-width, initial-scale=1">',
         f'<title>Tableau de bord AuditAI : {e(meta["repo"])}</title>', f'<style>{CSS}</style>',
         '</head>', '<body>', '<a class="skip" href="#constats">Aller à la liste des constats</a>',
         '<div class="wrap">', '<header>',
         f'<h1>Audit de {e(meta["repo"])}</h1>',
         f'<p class="meta">Commit <code>{e(meta["commit"])}</code> · {e(meta["generated_at"])} · '
         f'modèle {e(meta["model"])} · niveau de risque <strong>{e(risk["label"])}</strong> '
         f'({e(risk["rule"])})</p>',
         '<ol class="resume">' + "".join(f"<li>{e(l)}</li>" for l in resume) + '</ol>',
         '</header>', '<main>']

    # 4 cartes.
    h += ['<section aria-labelledby="t-chiffres"><h2 id="t-chiffres">Chiffres clés</h2><div class="cards">',
          f'<div class="card"><div class="k">Total des constats</div><div class="v">{total}</div></div>']
    h += [f'<div class="card card-{s}"><div class="k">{badge(s)}</div><div class="v">{par_sev[s]}</div></div>'
          for s in SEVERITIES]
    h.append('</div></section>')

    # Tableau axe × sévérité.
    lignes = "".join(
        f'<tr><th scope="row">{e(AXIS_LABELS[a])}</th>'
        + "".join(f'<td class="n">{counts[s][a]["confirmed"] + counts[s][a]["suspected"]}</td>' for s in SEVERITIES)
        + f'<td class="n">{sum(counts[s][a]["confirmed"] + counts[s][a]["suspected"] for s in SEVERITIES)}</td></tr>'
        for a in AXES)
    h += ['<section aria-labelledby="t-axes"><h2 id="t-axes">Constats par axe et par sévérité</h2>',
          '<table><caption>Nombre de constats (confirmés et suspectés)</caption><thead><tr><th scope="col">Axe</th>'
          + "".join(f'<th scope="col" class="n">{badge(s)}</th>' for s in SEVERITIES)
          + f'<th scope="col" class="n">Total</th></tr></thead><tbody>{lignes}</tbody></table></section>']

    # Top 5 des priorités.
    h += ['<section aria-labelledby="t-top"><h2 id="t-top">Top 5 des priorités</h2>']
    if plan:
        h.append('<ol class="top">' + "".join(
            f'<li>{badge(g["severity"])} <strong>{e(g["label"])}</strong> '
            f'<span class="small">({e(AXIS_LABELS.get(g["axis"], g["axis"]))}, effort {e(g["effort"])})</span><br>'
            f'{e(g["etapes"][0])} <span class="small">Où : {e(g["files"])}</span></li>' for g in plan[:5]) + '</ol>')
    else:
        h.append('<p>Aucune correction à prioriser sur les axes analysés.</p>')
    h.append('</section>')

    # Plan d'amélioration en 3 colonnes.
    h += ['<section aria-labelledby="t-plan"><h2 id="t-plan">Plan d\'amélioration</h2>',
          '<p class="small">Constats regroupés par règle. Corriger une règle traite toutes ses occurrences.</p>',
          '<div class="plan">']
    for code, libelle, explication in HORIZONS:
        groupe = [g for g in plan if g["horizon"] == code]
        contenu = "".join(
            f'<li>{badge(g["severity"])} <strong>{e(g["label"])}</strong><br>'
            f'<span class="small">{e(AXIS_LABELS.get(g["axis"], g["axis"]))} · effort {e(g["effort"])} · '
            f'{e(g["files"])}</span><br>{e(g["etapes"][0])}</li>' for g in groupe)
        h.append(f'<div class="col"><h3>{e(libelle)} ({len(groupe)})</h3><p class="small">{e(explication)}</p>'
                 + (f'<ul>{contenu}</ul>' if groupe else '<p class="small">Rien à faire.</p>') + '</div>')
    h += ['</div></section>']

    # Liste des constats, filtrable, fiche dépliable.
    options_axes = "".join(f'<option value="{a}">{e(AXIS_LABELS[a])}</option>' for a in AXES)
    options_sev = "".join(f'<option value="{s}">{e(SEVERITY_LABELS[s])}</option>' for s in SEVERITIES)
    h += ['<section id="constats" aria-labelledby="t-constats"><h2 id="t-constats">Tous les constats</h2>',
          '<div class="filters">',
          f'<label for="filtre-axe">Axe<select id="filtre-axe" data-filter="axis"><option value="">Tous les axes'
          f'</option>{options_axes}</select></label>',
          f'<label for="filtre-sev">Sévérité<select id="filtre-sev" data-filter="severity"><option value="">'
          f'Toutes les sévérités</option>{options_sev}</select></label>',
          f'<p id="compteur" class="small" role="status">{total} constat(s).</p></div>']
    if not findings:
        h.append('<p>Aucun constat sur les axes analysés.</p>')
    for n, (f, fiche) in enumerate(zip(findings, fiches), start=1):
        h.append(f'<details class="f" data-axis="{e(f.get("axis"))}" data-severity="{e(f.get("severity"))}">'
                 f'<summary><strong>{e(f.get("id") or n)}</strong> {badge(f.get("severity"))} '
                 f'<span>{e(f.get("title"))}</span> <span class="small">{e(AXIS_LABELS.get(f.get("axis"), f.get("axis")))}'
                 f' · {location(f)} · {e(STATUS_FR.get(f.get("status"), f.get("status")))}</span></summary>'
                 f'{fiche_html(f, fiche)}</details>')
    h += ['</section>',
          '<p class="small">Couverture, limites et erreurs de l\'audit : voir <code>audit.md</code>, en fin de '
          'rapport. Données brutes : <code>findings.json</code> et <code>coverage.json</code>.</p>',
          '</main>', '</div>', f'<script>{FILTER_JS}</script>', '</body>', '</html>']
    return "\n".join(h) + "\n"
