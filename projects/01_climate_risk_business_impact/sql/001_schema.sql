-- Climate Risk & Business Impact Analyzer -- schema
-- locations.is_synthetic_business_data flags the columns that are NOT
-- real climate data: industry/revenue/asset_value are illustrative.

CREATE TABLE IF NOT EXISTS climate_risk.locations (
    location_id                 TEXT PRIMARY KEY,
    name                        TEXT NOT NULL,
    lat                         DOUBLE PRECISION NOT NULL,
    lon                         DOUBLE PRECISION NOT NULL,
    industry                    TEXT,
    annual_revenue_usd          NUMERIC,
    asset_value_usd             NUMERIC,
    is_synthetic_business_data  BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS climate_risk.daily_climate (
    location_id         TEXT NOT NULL REFERENCES climate_risk.locations(location_id),
    date                DATE NOT NULL,
    temp_max_c          DOUBLE PRECISION,
    temp_min_c          DOUBLE PRECISION,
    precipitation_mm    DOUBLE PRECISION,
    windspeed_max_kmh   DOUBLE PRECISION,
    PRIMARY KEY (location_id, date)
);

CREATE TABLE IF NOT EXISTS climate_risk.risk_scores (
    location_id           TEXT NOT NULL REFERENCES climate_risk.locations(location_id),
    year                  INT NOT NULL,
    extreme_heat_days     INT NOT NULL,
    heavy_precip_days     INT NOT NULL,
    avg_temp_max_c        DOUBLE PRECISION,
    temp_anomaly_c        DOUBLE PRECISION,
    risk_score            DOUBLE PRECISION,
    computed_at           TIMESTAMPTZ NOT NULL DEFAULT now(),
    PRIMARY KEY (location_id, year)
);

CREATE TABLE IF NOT EXISTS climate_risk.scenario_financial_impact (
    location_id           TEXT NOT NULL REFERENCES climate_risk.locations(location_id),
    year                  INT NOT NULL,
    scenario              TEXT NOT NULL CHECK (scenario IN ('mild', 'moderate', 'severe')),
    estimated_impact_usd  NUMERIC,
    pct_of_asset_value    DOUBLE PRECISION,
    computed_at           TIMESTAMPTZ NOT NULL DEFAULT now(),
    PRIMARY KEY (location_id, year, scenario)
);

CREATE INDEX IF NOT EXISTS idx_daily_climate_date ON climate_risk.daily_climate(date);

-- Static H2O AutoML leaderboard snapshot displayed by the companion app.
CREATE TABLE IF NOT EXISTS climate_risk.automl_leaderboard (
    model_id                TEXT PRIMARY KEY,
    model_label             TEXT,
    snapshot_date           DATE,
    source_notebook         TEXT,
    algorithm               TEXT NOT NULL,
    rank                    INT NOT NULL,
    is_leader               BOOLEAN NOT NULL DEFAULT FALSE,
    target_column           TEXT,
    project_name            TEXT,
    trained_at              TIMESTAMPTZ,
    auc                     DOUBLE PRECISION,
    logloss                 DOUBLE PRECISION,
    aucpr                   DOUBLE PRECISION,
    mean_per_class_error    DOUBLE PRECISION,
    mae                     DOUBLE PRECISION,
    rmse                    DOUBLE PRECISION,
    mse                     DOUBLE PRECISION,
    rmsle                   DOUBLE PRECISION,
    mean_residual_deviance  DOUBLE PRECISION
);
CREATE INDEX IF NOT EXISTS idx_climate_risk_automl_rank ON climate_risk.automl_leaderboard(rank);

ALTER TABLE climate_risk.automl_leaderboard ADD COLUMN IF NOT EXISTS model_label TEXT;
ALTER TABLE climate_risk.automl_leaderboard ADD COLUMN IF NOT EXISTS snapshot_date DATE;
ALTER TABLE climate_risk.automl_leaderboard ADD COLUMN IF NOT EXISTS source_notebook TEXT;
