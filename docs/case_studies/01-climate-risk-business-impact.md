# Climate Risk & Business Impact Analyzer

[← Read the full project guide](../../projects/01_climate_risk_business_impact/README.md)

## Executive summary

A climate-risk analytics prototype that combines historical weather observations with clearly labelled illustrative business exposures. It translates selected weather indicators into transparent location-level risk scores and scenario-based estimates of potential asset impact.

## Business question

How can a business compare climate-related exposure across locations and explore how different illustrative severity scenarios could affect assets?

## Data and provenance

- **Real observations:** Open-Meteo historical archive data for daily maximum/minimum temperature, precipitation and maximum wind speed across ten US cities.
- **Synthetic exposure data:** industry, annual revenue and asset value are illustrative placeholders. They are flagged as synthetic in the database and are not real company financials.
- **Coverage:** the current build uses approximately three years of weather history.

## Analytical workflow

1. Retrieve historical weather observations from the keyless Open-Meteo API.
2. Validate required fields and acceptable ranges.
3. Load observations and synthetic location exposures into PostgreSQL.
4. Calculate annual location risk scores from extreme-heat days, heavy-precipitation days and a short-window temperature anomaly.
5. Apply mild, moderate and severe scenario multipliers to estimate illustrative financial impact.
6. Expose analytical views through Streamlit and Power BI.

## Measures and scenario logic

The transparent risk score is capped at 100:

```text
risk_score = min(100,
    extreme_heat_days × 1.5
  + heavy_precip_days × 2.0
  + max(temp_anomaly_c, 0) × 10.0
)
```

The estimated impact is:

```text
estimated_impact_usd = (risk_score / 100) × asset_value_usd × scenario_multiplier
```

Scenario multipliers are 2% (mild), 5% (moderate) and 12% (severe). These are illustrative assumptions, not actuarial loss estimates.

## Decision-support value

The prototype demonstrates how weather data, location exposure and scenario assumptions can be brought into a common analytical view. It can support exploratory comparisons and help identify where more detailed exposure data or specialist catastrophe modelling may be needed.

## Limitations and responsible interpretation

- This is a transparent demonstration heuristic, not a scientifically validated or actuarial climate-risk model.
- It has not been back-tested against real loss events.
- The temperature anomaly uses the earliest year in a short dataset, not a 30-year climate normal.
- The latest year may be incomplete and should be interpreted as year-to-date.
- Scenario multipliers are illustrative and are not derived from insurer claims, reinsurance pricing or a validated damage function.
- Synthetic business exposures must never be presented as actual client or company data.

## Reproducibility

See [data sources](../data_sources.md), [methodology and limitations](../methodology_climate_risk.md), the project pipeline at `projects/01_climate_risk_business_impact/pipeline.py`, and the [Power BI package](../../powerbi/01_climate_risk_business_impact/ClimateRisk.pbip).
