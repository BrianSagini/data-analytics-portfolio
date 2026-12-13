from pathlib import Path

import pytest

from scripts import create_env


def test_create_env_generates_required_unique_secrets(tmp_path, monkeypatch, capsys):
    template = tmp_path / ".env.example"
    destination = tmp_path / ".env"
    template.write_text(
        "POSTGRES_PASSWORD=\n"
        "AIRFLOW_DB_PASSWORD=\n"
        "ANALYTICS_RO_PASSWORD=\n"
        "AIRFLOW_ADMIN_PASSWORD=\n"
        "AIRFLOW_FERNET_KEY=\n"
        "AIRFLOW_JWT_SECRET=\n"
        "AIRFLOW_UID=50000\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(create_env, "TEMPLATE", template)
    monkeypatch.setattr(create_env, "DESTINATION", destination)

    create_env.main()

    values = dict(
        line.split("=", 1)
        for line in destination.read_text(encoding="utf-8").splitlines()
        if "=" in line and not line.startswith("#")
    )
    secret_names = {
        "POSTGRES_PASSWORD",
        "AIRFLOW_DB_PASSWORD",
        "ANALYTICS_RO_PASSWORD",
        "AIRFLOW_ADMIN_PASSWORD",
        "AIRFLOW_FERNET_KEY",
        "AIRFLOW_JWT_SECRET",
    }
    assert secret_names <= values.keys()
    assert all(values[name] for name in secret_names)
    assert len({values[name] for name in secret_names}) == len(secret_names)
    assert values["AIRFLOW_UID"] == "50000"
    output = capsys.readouterr().out
    assert all(values[name] not in output for name in secret_names)


def test_create_env_refuses_to_overwrite_existing_file(tmp_path, monkeypatch):
    template = tmp_path / ".env.example"
    destination = tmp_path / ".env"
    template.write_text("POSTGRES_PASSWORD=\n", encoding="utf-8")
    destination.write_text("KEEP_ME=unchanged\n", encoding="utf-8")
    monkeypatch.setattr(create_env, "TEMPLATE", template)
    monkeypatch.setattr(create_env, "DESTINATION", destination)

    with pytest.raises(SystemExit, match="already exists"):
        create_env.main()

    assert destination.read_text(encoding="utf-8") == "KEEP_ME=unchanged\n"
