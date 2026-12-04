# AuditAI — Hackathon Onepoint × Epitech

Audit automatisé d'un dépôt sur trois axes : sécurité, accessibilité, Green IT.

**État : socle et exploration.** Les agents et la validation restent à implémenter.

## Installation (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Utilisation
```powershell
python main.py --repo targets/audit-00-echauffement
python main.py --repo targets/audit-finale --axis security
python -m unittest discover -s tests -t .
```
Code retour 1 : le rapport contient des erreurs et l'audit est incomplet.

## Répartition
| Membre | Fichiers |
|---|---|
| 1 | security.md/json, security_tools.py, validator.py/md |
| 2 | accessibility.md/json, accessibility_tools.py, reporter.py |
| 3 | green-it.md/json, green_tools.py, explorer.py, runner.py, main.py |
