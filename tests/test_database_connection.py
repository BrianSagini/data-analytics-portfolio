from shared.database.connection import _resolve_database_url


def test_environment_database_url_takes_precedence_and_normalizes_driver(monkeypatch):
    monkeypatch.setenv("ANALYTICS_DATABASE_URL", "postgresql://analytics:secret@postgres:5432/analytics")
    assert _resolve_database_url() == "postgresql+psycopg2://analytics:secret@postgres:5432/analytics"
