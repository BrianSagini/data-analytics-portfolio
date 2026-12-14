from scripts.run_pipelines import PROJECTS, load_pipeline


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
