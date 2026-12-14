"""Run the portfolio's four analytics pipelines directly, without an orchestrator.

Usage:
    python scripts/run_pipelines.py
    python scripts/run_pipelines.py --project climate
    python scripts/run_pipelines.py --project dark-store
    python scripts/run_pipelines.py --project hiring
    python scripts/run_pipelines.py --project fraud

The script applies each project's idempotent 001_schema.sql before loading data.
"""
from __future__ import annotations

import argparse
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

PROJECTS = {
    "climate": "projects/01_climate_risk_business_impact",
    "dark-store": "projects/02_dark_store_intelligence",
    "hiring": "projects/03_ai_hiring_bias_detector",
    "fraud": "projects/04_fraud_pattern_evolution",
}


def log(message: str) -> None:
    print(message, flush=True)


def apply_schemas(selected: list[str]) -> None:
    from shared.database import run_sql_file

    for key in selected:
        schema_file = ROOT / PROJECTS[key] / "sql" / "001_schema.sql"
        log(f"[schema] {key}: {schema_file.relative_to(ROOT)}")
        run_sql_file(str(schema_file))


def run_climate() -> dict:
    from projects_01_climate import pipeline
    return {}


def run_project(key: str) -> dict:
    started = time.monotonic()
    if key == "climate":
        from projects.01_climate_risk_business_impact import pipeline
    elif key == "dark-store":
        from projects.02_dark_store_intelligence import pipeline
    elif key == "hiring":
        from projects.03_ai_hiring_bias_detector import pipeline
    else:
        from projects.04_fraud_pattern_evolution import pipeline

    results: dict[str, object] = {}

    def record(label: str, value: object) -> None:
        results[label] = value
        log(f"[{key}] {label}: {value}")

    if key == "climate":
        record("locations_loaded", pipeline.load_locations())
        climate = pipeline.extract_all_locations()
        report = pipeline.validate_climate(climate)
        report.raise_if_invalid()
        record("climate_rows_validated", report.valid_rows)
        record("climate_rows_loaded", pipeline.load_daily_climate(climate))
        record("risk_score_rows", pipeline.compute_and_load_risk_scores())
        record("financial_impact_rows", pipeline.compute_and_load_financial_impact())
    elif key == "dark-store":
        record("stores_loaded", pipeline.load_stores())
        raw = pipeline.extract_transactions()
        clean = pipeline.clean_transactions(raw)
        report = pipeline.validate_transactions(clean)
        report.raise_if_invalid()
        record("source_rows", len(raw))
        record("clean_rows_validated", report.valid_rows)
        products = pipeline.build_products(clean)
        orders = pipeline.build_orders(clean)
        items = pipeline.build_order_items(clean)
        inventory = pipeline.simulate_inventory(items)
        record("products_loaded", pipeline.load_products(products))
        record("orders_loaded", pipeline.load_orders(orders))
        record("order_items_loaded", pipeline.load_order_items(items))
        record("inventory_snapshots_loaded", pipeline.load_inventory(inventory))
        for table, count in pipeline.compute_and_load_analytics().items():
            record(f"{table}_rows", count)
    elif key == "hiring":
        candidates = pipeline.generate_candidates()
        funnel = pipeline.run_funnel(candidates)
        report = pipeline.validate_funnel(funnel)
        report.raise_if_invalid()
        record("candidates_validated", report.valid_rows)
        record("candidates_loaded", pipeline.load_candidates(funnel))
        record("fairness_metric_rows", pipeline.compute_and_load_fairness_metrics())
        record("audit_model_coefficients", pipeline.train_and_load_audit_model())
    else:
        accounts, transactions = pipeline.generate_transactions()
        report = pipeline.validate_transactions(transactions)
        report.raise_if_invalid()
        record("accounts_generated", len(accounts))
        record("transactions_validated", report.valid_rows)
        record("accounts_loaded", pipeline.load_accounts(accounts))
        record("transactions_loaded", pipeline.load_transactions(transactions))
        graph = pipeline.compute_graph_metrics(transactions)
        record("graph_metrics_loaded", pipeline.load_graph_metrics(graph))
        scores = pipeline.detect_anomalies(transactions)
        record("anomaly_scores_loaded", pipeline.load_anomaly_scores(scores))
        record("model_evaluation", pipeline.evaluate_model_and_load())
        record("fraud_trend_rows", pipeline.compute_and_load_trends())
        record("explainable_alert_rows", pipeline.generate_explainable_alerts())

    record("elapsed_seconds", round(time.monotonic() - started, 2))
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Run analytics portfolio pipelines directly.")
    parser.add_argument("--project", choices=["all", *PROJECTS], default="all")
    args = parser.parse_args()

    if not os.environ.get("ANALYTICS_DATABASE_URL"):
        parser.error("ANALYTICS_DATABASE_URL must be set (use the Docker Compose pipeline service).")

    selected = list(PROJECTS) if args.project == "all" else [args.project]
    apply_schemas(selected)
    failures = {}
    for key in selected:
        log(f"\n=== Starting {key} ===")
        try:
            run_project(key)
            log(f"=== Completed {key} ===\n")
        except Exception as exc:  # noqa: BLE001 - report the project failure and continue other projects
            failures[key] = f"{type(exc).__name__}: {exc}"
            log(f"=== FAILED {key}: {failures[key]} ===\n")

    if failures:
        log(f"Pipeline failures: {failures}")
        return 1
    log("All selected pipelines completed successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
