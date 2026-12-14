-- AI Hiring Bias Detector -- schema. Every row in this schema is 100%
-- SYNTHETIC (candidates.is_synthetic is always true) -- see
-- docs/methodology_hiring_bias.md.

CREATE TABLE IF NOT EXISTS hiring_bias.candidates (
    candidate_id          TEXT PRIMARY KEY,
    gender                TEXT NOT NULL,
    ethnicity              TEXT NOT NULL,
    education_level       TEXT,
    years_experience      DOUBLE PRECISION,
    role_family           TEXT,
    application_source    TEXT,
    application_date      DATE,
    qualification_score   DOUBLE PRECISION,
    reached_screen        BOOLEAN NOT NULL,
    reached_interview     BOOLEAN NOT NULL,
    reached_offer         BOOLEAN NOT NULL,
    reached_hire          BOOLEAN NOT NULL,
    is_synthetic          BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS hiring_bias.fairness_metrics (
    group_attribute            TEXT NOT NULL,
    group_value                TEXT NOT NULL,
    stage                      TEXT NOT NULL,
    total_at_risk              INT,
    passed                     INT,
    selection_rate             DOUBLE PRECISION,
    reference_group            TEXT,
    reference_selection_rate   DOUBLE PRECISION,
    adverse_impact_ratio       DOUBLE PRECISION,
    computed_at                TIMESTAMPTZ NOT NULL DEFAULT now(),
    PRIMARY KEY (group_attribute, group_value, stage)
);

CREATE TABLE IF NOT EXISTS hiring_bias.audit_model_coefficients (
    feature       TEXT PRIMARY KEY,
    coef_mean     DOUBLE PRECISION,
    coef_ci_low   DOUBLE PRECISION,
    coef_ci_high  DOUBLE PRECISION
);

-- Static H2O AutoML leaderboard snapshot displayed by the companion app.
CREATE TABLE IF NOT EXISTS hiring_bias.automl_leaderboard (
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
CREATE INDEX IF NOT EXISTS idx_hiring_bias_automl_rank ON hiring_bias.automl_leaderboard(rank);

ALTER TABLE hiring_bias.automl_leaderboard ADD COLUMN IF NOT EXISTS model_label TEXT;
ALTER TABLE hiring_bias.automl_leaderboard ADD COLUMN IF NOT EXISTS snapshot_date DATE;
ALTER TABLE hiring_bias.automl_leaderboard ADD COLUMN IF NOT EXISTS source_notebook TEXT;
