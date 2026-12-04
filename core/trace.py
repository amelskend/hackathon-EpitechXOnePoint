"""Traces des appels au modèle local (constitution, articles 2 et 7).

Chaque appel au modèle ajoute une ligne JSON dans traces/<dépôt>/<axe>-llm.jsonl,
à la racine du projet AuditAI. Le prompt et la réponse sont masqués par
mask_secret avant l'écriture : aucune valeur sensible n'arrive sur le disque.
Les traces ne sont jamais écrites dans targets/ (dépôts audités, lecture seule).
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

from core.masking import mask_data, mask_secret

PROJECT_ROOT = Path(__file__).resolve().parent.parent
TRACES_ROOT = PROJECT_ROOT / "traces"
TARGETS_ROOT = PROJECT_ROOT / "targets"
SAFE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


def trace_path(repo_name: str, axis: str, traces_root: Path = TRACES_ROOT) -> Path:
    """Calcule le chemin traces/<repo_name>/<axis>-llm.jsonl et vérifie qu'il est sûr.

    Refuse (ValueError) un nom avec séparateur ou « .. », un dossier de traces
    situé dans targets/, ou un chemin final qui sortirait du dossier de traces.
    """
    for nom in (repo_name, axis):
        if not SAFE_NAME.match(nom or "") or ".." in nom:
            raise ValueError(f"nom de trace invalide : {nom!r}")
    racine = Path(traces_root).resolve()
    if racine.is_relative_to(TARGETS_ROOT.resolve()):
        raise ValueError("les traces ne doivent jamais être écrites dans targets/")
    chemin = (racine / repo_name / f"{axis}-llm.jsonl").resolve()
    if not chemin.is_relative_to(racine):
        raise ValueError("chemin de trace hors du dossier de traces")
    return chemin


def log_llm_call(repo_name: str, axis: str, model: str, params: dict, prompt, response,
                 verdict: str | None, duration: float | None, error: str | None = None,
                 traces_root: Path = TRACES_ROOT) -> Path:
    """Ajoute UNE ligne JSON décrivant un appel au modèle, et renvoie le chemin du fichier.

    - prompt et response peuvent être du texte ou une structure (liste de messages) :
      toutes les chaînes sont masquées par mask_secret ;
    - error (facultatif) garde le motif d'un appel en échec, masqué lui aussi ;
    - une erreur d'écriture (OSError) remonte à l'appelant, qui la range dans errors.
    """
    chemin = trace_path(repo_name, axis, traces_root)
    ligne = {
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "repo": repo_name,
        "axis": axis,
        "model": model,
        "params": mask_data(params),
        "prompt": mask_data(prompt),
        "response": mask_data(response),
        "verdict": verdict,
        "duration_s": duration,
        "error": mask_secret(error),
    }
    chemin.parent.mkdir(parents=True, exist_ok=True)
    with open(chemin, "a", encoding="utf-8") as fichier:
        fichier.write(json.dumps(ligne, ensure_ascii=False) + "\n")
    return chemin
