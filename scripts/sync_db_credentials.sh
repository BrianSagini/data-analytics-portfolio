#!/usr/bin/env bash
# Synchronize the PostgreSQL roles with the private .env file.
# Uses the container's local socket authentication; no database password prompt.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

if [[ ! -f .env ]]; then
  echo "Missing .env. Run: python scripts/create_env.py" >&2
  exit 1
fi

set -a
# shellcheck disable=SC1091
source .env
set +a

: "${POSTGRES_USER:?POSTGRES_USER is required in .env}"
: "${POSTGRES_PASSWORD:?POSTGRES_PASSWORD is required in .env}"
: "${ANALYTICS_DB_NAME:?ANALYTICS_DB_NAME is required in .env}"
: "${ANALYTICS_RO_USER:?ANALYTICS_RO_USER is required in .env}"
: "${ANALYTICS_RO_PASSWORD:?ANALYTICS_RO_PASSWORD is required in .env}"

echo "Waiting for the analytics database and dashboard role to finish initializing..."
ready=false
for attempt in {1..30}; do
  if docker compose exec -T postgres psql \
      -U "$POSTGRES_USER" \
      -d "$ANALYTICS_DB_NAME" \
      -Atqc "SELECT 1 WHERE EXISTS (SELECT 1 FROM pg_roles WHERE rolname = '$ANALYTICS_RO_USER') AND EXISTS (SELECT 1 FROM information_schema.schemata WHERE schema_name = 'climate_risk') AND EXISTS (SELECT 1 FROM information_schema.schemata WHERE schema_name = 'dark_store') AND EXISTS (SELECT 1 FROM information_schema.schemata WHERE schema_name = 'hiring_bias') AND EXISTS (SELECT 1 FROM information_schema.schemata WHERE schema_name = 'fraud_pattern')" 2>/dev/null | grep -qx "1"; then
    ready=true
    break
  fi
  sleep 2
done
if [[ "$ready" != true ]]; then
  echo "The analytics database and dashboard role were not ready within 60 seconds." >&2
  docker compose logs --tail=30 postgres >&2 || true
  exit 1
fi

docker compose exec -T postgres psql \
  -U "$POSTGRES_USER" \
  -d "$ANALYTICS_DB_NAME" \
  -v writer_role="$POSTGRES_USER" \
  -v writer_password="$POSTGRES_PASSWORD" \
  -v reader_role="$ANALYTICS_RO_USER" \
  -v reader_password="$ANALYTICS_RO_PASSWORD" \
  -v database_name="$ANALYTICS_DB_NAME" <<'SQL'
ALTER ROLE :"writer_role" WITH PASSWORD :'writer_password';
ALTER ROLE :"reader_role" WITH PASSWORD :'reader_password';
GRANT CONNECT ON DATABASE :"database_name" TO :"reader_role";
GRANT USAGE ON SCHEMA climate_risk, dark_store, hiring_bias, fraud_pattern TO :"reader_role";
GRANT SELECT ON ALL TABLES IN SCHEMA climate_risk, dark_store, hiring_bias, fraud_pattern TO :"reader_role";
ALTER DEFAULT PRIVILEGES FOR ROLE :"writer_role" IN SCHEMA climate_risk GRANT SELECT ON TABLES TO :"reader_role";
ALTER DEFAULT PRIVILEGES FOR ROLE :"writer_role" IN SCHEMA dark_store GRANT SELECT ON TABLES TO :"reader_role";
ALTER DEFAULT PRIVILEGES FOR ROLE :"writer_role" IN SCHEMA hiring_bias GRANT SELECT ON TABLES TO :"reader_role";
ALTER DEFAULT PRIVILEGES FOR ROLE :"writer_role" IN SCHEMA fraud_pattern GRANT SELECT ON TABLES TO :"reader_role";
SQL

echo "PostgreSQL writer and dashboard-reader credentials synchronized. Secret values were not displayed."
