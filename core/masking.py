"""Masquage des secrets (constitution, article 7).

Toute chaîne qui sort d'AuditAI (extrait evidence, rapport, trace du modèle)
passe par mask_secret : une valeur sensible est remplacée par ses 4 premiers
caractères suivis de « **** ». Une valeur courte (8 caractères ou moins) est
entièrement remplacée par « **** », sinon ses 4 premiers caractères la
révéleraient presque en entier.

Le masquage est idempotent : mask_secret(mask_secret(t)) == mask_secret(t).
Un validator peut donc comparer un extrait masqué à mask_secret(ligne réelle)
sans jamais manipuler la valeur en clair.
"""

from __future__ import annotations

import re

MASK = "****"
VISIBLE_CHARS = 4
SHORT_VALUE = 8  # jusqu'à 8 caractères, rien n'est laissé visible

# 1. Clé privée PEM : l'en-tête et le pied restent, le contenu est masqué.
#    Le pied est facultatif (extrait tronqué ou sur une seule ligne).
PRIVATE_KEY = re.compile(
    r"(-----BEGIN [A-Z ]*PRIVATE KEY(?: BLOCK)?-----)(\s*)(.*?)(\s*)(-----END [A-Z ]*PRIVATE KEY(?: BLOCK)?-----|\Z)",
    re.DOTALL,
)

# 2. En-tête Authorization : « Authorization: Bearer xxx », « "authorization": "Basic xxx" ».
AUTHORIZATION = re.compile(
    r"""(authorization["']?\s*[:=]\s*["']?(?:(?:bearer|basic|token|digest)\s+)?)([^\s"'`,;]+)""",
    re.IGNORECASE,
)

# 3. Affectation d'une valeur à un nom sensible : api_key=, apiKey: , "password": , SECRET_KEY=, x-api-token: ...
SENSITIVE_NAME = r"[\w.-]*(?:api[_-]?key|secret|passw(?:or)?d|pwd|token|private[_-]?key|credential)[\w-]*"
ASSIGNMENT = re.compile(
    rf"""(\b{SENSITIVE_NAME}["']?\s*(?:=|:|=>)\s*["'`]?)([^\s"'`,;)}}\]<>]+)""",
    re.IGNORECASE,
)

# 4. Identifiants d'URL : scheme://utilisateur:motdepasse@hôte
URL_CREDENTIALS = re.compile(r"(://[^\s:/@]+:)([^\s@/]+)(@)")

# 5. Formats de jetons reconnaissables même sans nom de variable.
TOKEN_FORMATS = re.compile(
    r"\b("
    r"sk-[A-Za-z0-9_-]{16,}"                  # OpenAI et compatibles
    r"|(?:sk|rk|pk)_(?:live|test)_[A-Za-z0-9]{16,}"  # Stripe
    r"|gh[pousr]_[A-Za-z0-9]{30,}"            # GitHub
    r"|github_pat_[A-Za-z0-9_]{30,}"          # GitHub (fine-grained)
    r"|xox[abprs]-[A-Za-z0-9-]{10,}"          # Slack
    r"|AKIA[0-9A-Z]{16}"                      # AWS (identifiant de clé d'accès)
    r"|AIza[0-9A-Za-z_-]{35}"                 # Google API
    r"|eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}"  # JWT
    r")"
)


def mask_value(value: str) -> str:
    """Masque UNE valeur : 4 premiers caractères + ****, ou **** seul si elle est courte."""
    if value.endswith(MASK):
        return value  # déjà masquée : on ne la modifie plus (idempotence)
    if len(value) <= SHORT_VALUE:
        return MASK
    return value[:VISIBLE_CHARS] + MASK


def mask_secret(text: str | None) -> str | None:
    """Repère les valeurs sensibles d'un texte et les masque ; le reste du texte est inchangé.

    Ordre : clés privées, en-têtes Authorization, affectations à un nom sensible,
    identifiants dans une URL, puis formats de jetons connus. None est renvoyé tel quel.
    """
    if not text:
        return text

    def cle_privee(m: re.Match) -> str:
        contenu = m.group(3)
        return m.group(1) + m.group(2) + (mask_value(contenu.strip()) if contenu.strip() else "") + m.group(4) + m.group(5)

    texte = PRIVATE_KEY.sub(cle_privee, text)
    texte = AUTHORIZATION.sub(lambda m: m.group(1) + mask_value(m.group(2)), texte)
    texte = ASSIGNMENT.sub(lambda m: m.group(1) + mask_value(m.group(2)), texte)
    texte = URL_CREDENTIALS.sub(lambda m: m.group(1) + mask_value(m.group(2)) + m.group(3), texte)
    texte = TOKEN_FORMATS.sub(lambda m: mask_value(m.group(1)), texte)
    return texte


def mask_data(data):
    """Applique mask_secret à toutes les chaînes d'une structure (dict, list, tuple), récursivement."""
    if isinstance(data, str):
        return mask_secret(data)
    if isinstance(data, dict):
        return {cle: mask_data(valeur) for cle, valeur in data.items()}
    if isinstance(data, (list, tuple)):
        return [mask_data(valeur) for valeur in data]
    return data
