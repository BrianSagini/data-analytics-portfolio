#!/usr/bin/env python3
"""Create a private .env file with unique PostgreSQL credentials."""
from __future__ import annotations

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
            "Edit it manually if you intend to rotate credentials."
        )
    if not TEMPLATE.is_file():
        raise SystemExit(".env.example was not found; run this script from a complete repository checkout.")

    values = {
        "POSTGRES_PASSWORD": secrets.token_urlsafe(32),
        "ANALYTICS_RO_PASSWORD": secrets.token_urlsafe(32),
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

    descriptor = os.open(DESTINATION, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
        handle.write("\n".join(updated) + "\n")
    print("Created .env with unique PostgreSQL credentials. Secret values were not displayed.")
    print("Keep .env private; it is excluded from Git by .gitignore.")


if __name__ == "__main__":
    main()
