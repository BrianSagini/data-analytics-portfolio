# Power BI report source and packaging

This monorepo contains text-based Power BI Project (PBIP) packages for all four portfolio projects. The standalone repositories remain the canonical authoring sources; synchronize changes deliberately and record the source commit used.

| Project | PBIP entry point | Tracked package files | Canonical source |
|---|---|---:|---|
| Climate Risk & Business Impact | [ClimateRisk.pbip](01_climate_risk_business_impact/ClimateRisk.pbip) | 42 | [Standalone repository](https://github.com/BrianSagini/climate-risk-business-impact-analyzer/tree/master/powerbi) |
| Dark Store Intelligence | [DarkStoreIntelligence.pbip](02_dark_store_intelligence/DarkStoreIntelligence.pbip) | 44 | [Standalone repository](https://github.com/BrianSagini/dark-store-intelligence-dashboard/tree/master/powerbi) |
| AI Hiring Bias Detector | [HiringBiasDetector.pbip](03_ai_hiring_bias_detector/HiringBiasDetector.pbip) | 39 | [Standalone repository](https://github.com/BrianSagini/ai-hiring-bias-detector/tree/master/powerbi) |
| Fraud Pattern Evolution | [FraudPatternEvolution.pbip](04_fraud_pattern_evolution/FraudPatternEvolution.pbip) | 33 | [Standalone repository](https://github.com/BrianSagini/fraud-pattern-evolution-tracker/tree/master/powerbi) |

## Canonical source snapshots used for synchronization

| Project | Standalone source commit |
|---|---|
| Climate Risk & Business Impact | `4bc99ced619538ff43957c96d6289c2dc345348e` |
| Dark Store Intelligence | `80f354cf7e7391eb741047968a6a3cc51593fda1` |
| AI Hiring Bias Detector | `f4c237aed0163d8933f940bccd8e9488a981cf44` |
| Fraud Pattern Evolution | `26fea5f961292999fae062f40a86079a8fa86ec5` |

## Integrity verification

A file-by-file comparison was performed against the corresponding standalone repository trees. At the recorded source snapshots, all report package files in the four standalone repositories are present in this monorepo and their Git blob hashes match. This confirms that the text assets were copied without content drift.

The check covers the root `.pbip` entry points, report metadata, page definitions, visual JSON, themes, semantic-model metadata, model definitions and TMDL tables.

## Validation boundary

- **Verified:** all four package file inventories match their canonical standalone repository trees.
- **Verified:** restored report-to-semantic-model relative paths in the Climate Risk and Dark Store `definition.pbir` files.
- **Not yet verified:** opening, refreshing and rendering every report in Power BI Desktop. This requires the desktop application and a suitable PostgreSQL data source configuration. Do not describe the reports as Desktop-validated until this is done.

## Safe synchronization procedure

1. Treat the standalone project repository as the canonical authoring source.
2. Copy the complete report folder, semantic model folder, and root `.pbip` file together.
3. Preserve relative paths and all theme, report definition, visual, model, culture, relationship, and TMDL files.
4. Record the source commit SHA in this document.
5. Run `python scripts/validate_powerbi_packages.py` after synchronization.
6. Open each report in Power BI Desktop and verify the semantic-model connection, data-source configuration, page rendering and visuals.
7. Do not copy credentials, local caches, `.pbix` binaries, or machine-specific connection settings.
