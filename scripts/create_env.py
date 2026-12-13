#!/usr/bin/env python3
"""Create a local .env file with unique development secrets.

The script never prints secret values and refuses to overwrite an existing
.env file. Run it from the repository root with Python 3.10+.
"""
from __future__ import annotations

import base64
import os
import secrets
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / ".env.example"
DESTINATION = ROOT / ".env"


def main() -> None:
    if DESTINATION.exists():
        raise SystemExit(
            ".env already exists; it was left unchanged. "
            "Back it up and edit it manually if you intend to rotate credentials."
        )
    if not TEMPLATE.is_file():
        raise SystemExit(".env.example was not found; run this script from a complete repository checkout.")

    fernet_key = base64.urlsafe_b64encode(secrets.token_bytes(32)).decode("ascii")
    values = {
        "POSTGRES_PASSWORD": secrets.token_urlsafe(32),
        "AIRFLOW_DB_PASSWORD": secrets.token_urlsafe(32),
        "ANALYTICS_RO_PASSWORD": secrets.token_urlsafe(32),
        "AIRFLOW_ADMIN_PASSWORD": secrets.token_urlsafe(32),
        "AIRFLOW_FERNET_KEY": fernet_key,
        "AIRFLOW_JWT_SECRET": secrets.token_urlsafe(48),
    }

    lines = TEMPLATE.read_text(encoding="utf-8").splitlines()
    updated: list[str] = []
    replaced: set[str] = set()
    for line in lines:
        key, separator, _value = line.partition("=")
        if separator and key in values:
            updated.append(f"{key}={values[key]}")
            replaced.add(key)
        else:
            updated.append(line)

    missing = set(values) - replaced
    if missing:
        raise SystemExit(f".env.example is missing required keys: {', '.join(sorted(missing))}")

    # O_EXCL prevents overwriting a file created between the earlier existence
    # check and this write. The 0o600 mode protects the secrets on POSIX hosts.
    descriptor = os.open(DESTINATION, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
        handle.write("\n".join(updated) + "\n")
    print("Created .env with unique secrets. Secret values were not displayed.")
    print("Keep .env private; it is excluded from Git by .gitignore.")


if __name__ == "__main__":
    main()
