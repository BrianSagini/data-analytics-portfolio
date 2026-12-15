import json

from scripts.run_pipelines import PROJECTS, load_pipeline
from scripts.load_automl_snapshots import SNAPSHOT_FILE


def test_all_direct_pipeline_modules_load_and_expose_expected_steps():
    expected = {
        "climate": {"extract_all_locations", "validate_climate", "load_locations", "load_daily_climate"},
        "dark-store": {"extract_transactions", "clean_transactions", "validate_transactions", "load_stores"},
        "hiring": {"generate_candidates", "run_funnel", "validate_funnel", "load_candidates"},
        "fraud": {"generate_transactions", "validate_transactions", "load_accounts", "load_transactions"},
    }

    assert set(PROJECTS) == set(expected)
    for project, functions in expected.items():
        module = load_pipeline(project)
        assert all(callable(getattr(module, name, None)) for name in functions)


def test_sourced_automl_snapshots_cover_all_projects_and_have_ranked_leaders():
    payload = json.loads(SNAPSHOT_FILE.read_text(encoding="utf-8"))
    snapshots = {item["schema"]: item for item in payload["snapshots"]}

    assert set(snapshots) == {"climate_risk", "dark_store", "hiring_bias", "fraud_pattern"}
    for schema, snapshot in snapshots.items():
        rows = snapshot["records"]
        assert rows
        assert rows[0]["rank"] == 1
        assert rows[0]["is_leader"] is True
        assert sum(row["is_leader"] for row in rows) == 1
        assert all(row["model_id"].startswith(f"{schema}-snapshot-") for row in rows)
        assert all(row["source_notebook"] for row in rows)
