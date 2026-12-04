
import argparse
import json
import subprocess
from pathlib import Path


def scan_secrets(text):
    result = subprocess.run(
        [
            "gitleaks",
            "stdin",
            "--report-format", "json",
            "--report-path", "-",
            "--no-banner",
            "--ignore-gitleaks-allow",
            "--exit-code", "10"
        ],
        input=text,
        capture_output=True,
        text=True,
        encoding="utf-8"
    )

    if result.returncode == 0:
        return []

    if result.returncode != 10:
        raise RuntimeError("Gitleaks execution failed")

    findings = json.loads(result.stdout)

    if not findings:
        raise RuntimeError("Missing scanner findings")

    return findings


def sanitize_trace(filepath):
    path = Path(filepath)

    if not path.is_file():
        raise FileNotFoundError(path)

    text = path.read_text(encoding="utf-8-sig")

    findings = scan_secrets(text)

    secrets = {
        finding["Secret"]
        for finding in findings
        if finding.get("Secret")
    }

    for secret in sorted(secrets, key=len, reverse=True):
        text = text.replace(secret, "[REDACTED]")

    # Verify the sanitized content before saving
    if scan_secrets(text):
        raise RuntimeError(
            "Remaining secrets detected. Do not commit."
        )

    if path.suffix.lower() == ".json":
        json.loads(text)

    path.write_text(text, encoding="utf-8")

    print(f"File sanitized: {path}")
    print(f"Unique secrets removed: {len(secrets)}")
    print("Gitleaks verification passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Remove detected secrets from audit exports"
    )

    parser.add_argument("file")
    args = parser.parse_args()

    try:
        sanitize_trace(args.file)
    except Exception as error:
        print(f"Sanitization failed: {type(error).__name__}")
        print(str(error))
        raise SystemExit(1)
