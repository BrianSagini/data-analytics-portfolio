#!/usr/bin/env python3
"""Validate the structure and internal references of the four PBIP packages."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POWERBI = ROOT / "powerbi"
PROJECTS = (
    ("01_climate_risk_business_impact", "ClimateRisk"),
    ("02_dark_store_intelligence", "DarkStoreIntelligence"),
    ("03_ai_hiring_bias_detector", "HiringBiasDetector"),
    ("04_fraud_pattern_evolution", "FraudPatternEvolution"),
)
JSON_SUFFIXES = {".json", ".pbip", ".pbir", ".pbism"}


def load_json(path: Path) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"{path.relative_to(ROOT)} is not valid JSON: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"{path.relative_to(ROOT)} must contain a JSON object")
    return value


def validate_project(folder_name: str, artifact_name: str) -> list[str]:
    errors: list[str] = []
    folder = POWERBI / folder_name
    entrypoint = folder / f"{artifact_name}.pbip"

    if not entrypoint.is_file():
        return [f"Missing PBIP entry point: {entrypoint.relative_to(ROOT)}"]

    try:
        pbip = load_json(entrypoint)
        artifacts = pbip.get("artifacts", [])
        report_ref = next((item.get("report") for item in artifacts if isinstance(item, dict) and item.get("report")), None)
        if not isinstance(report_ref, dict) or not report_ref.get("path"):
            raise ValueError(f"{entrypoint.relative_to(ROOT)} has no report artifact path")

        report_dir = (folder / report_ref["path"]).resolve()
        if not report_dir.is_dir():
            raise ValueError(f"PBIP report directory does not exist: {report_ref['path']}")

        pbir_path = report_dir / "definition.pbir"
        report_json_path = report_dir / "definition" / "report.json"
        pages_json_path = report_dir / "definition" / "pages" / "pages.json"
        for required in (pbir_path, report_json_path, pages_json_path):
            if not required.is_file():
                raise ValueError(f"Missing required report file: {required.relative_to(ROOT)}")

        pbir = load_json(pbir_path)
        dataset = pbir.get("datasetReference", {}).get("byPath", {}).get("path")
        if not dataset:
            raise ValueError(f"{pbir_path.relative_to(ROOT)} has no datasetReference.byPath.path")

        model_dir = (report_dir / dataset).resolve()
        if not model_dir.is_dir():
            raise ValueError(f"Semantic model path does not resolve: {dataset}")
        for required in (model_dir / "definition.pbism", model_dir / "definition" / "model.tmdl"):
            if not required.is_file():
                raise ValueError(f"Missing required semantic model file: {required.relative_to(ROOT)}")

        page_files = list((report_dir / "definition" / "pages").glob("page*/page.json"))
        visual_files = list((report_dir / "definition" / "pages").rglob("visual.json"))
        table_files = list((model_dir / "definition" / "tables").glob("*.tmdl"))
        if not page_files:
            raise ValueError(f"No page definitions found under {report_dir.relative_to(ROOT)}")
        if not visual_files:
            raise ValueError(f"No visual definitions found under {report_dir.relative_to(ROOT)}")
        if not table_files:
            raise ValueError(f"No semantic model TMDL tables found under {model_dir.relative_to(ROOT)}")

        # Parse all JSON-based PBIP assets, including visual definitions and platform metadata.
        for path in folder.rglob("*"):
            if path.is_file() and (path.suffix.lower() in JSON_SUFFIXES or path.name == ".platform"):
                load_json(path)

        return [
            f"{artifact_name}: OK — {len(page_files)} pages, {len(visual_files)} visuals, "
            f"{len(table_files)} semantic tables."
        ]
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append(f"{artifact_name}: {exc}")
        return errors


def main() -> int:
    results: list[str] = []
    failed = False
    for folder_name, artifact_name in PROJECTS:
        result = validate_project(folder_name, artifact_name)
        results.extend(result)
        failed |= any(line.startswith(f"{artifact_name}:") and " OK " not in line for line in result)

    for line in results:
        print(line)
    if failed:
        print("Power BI package validation failed.", file=sys.stderr)
        return 1
    print("All four PBIP packages passed structural validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
