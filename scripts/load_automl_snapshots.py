"""Load the sourced historical H2O leaderboard snapshots into PostgreSQL."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT_FILE = ROOT / "data" / "automl_leaderboards.json"


def load_snapshots(schemas: list[str] | None = None) -> dict[str, int]:
    from shared.database import upsert_dataframe

    payload = json.loads(SNAPSHOT_FILE.read_text(encoding="utf-8"))
    selected = set(schemas or [item["schema"] for item in payload["snapshots"]])
    counts: dict[str, int] = {}
    for snapshot in payload["snapshots"]:
        schema = snapshot["schema"]
        if schema not in selected:
            continue
        frame = pd.DataFrame(snapshot["records"])
        counts[schema] = upsert_dataframe(
            frame,
            schema=schema,
            table="automl_leaderboard",
            key_columns=["model_id"],
        )
        print(
            f"[automl] {schema}: loaded {counts[schema]} sourced leaderboard rows "
            f"(snapshot date {snapshot['snapshot_date']})",
            flush=True,
        )
    missing = selected - counts.keys()
    if missing:
        raise ValueError(f"No AutoML snapshot found for schemas: {sorted(missing)}")
    return counts


if __name__ == "__main__":
    load_snapshots()
