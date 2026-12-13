# Power BI report source and packaging

This monorepo now contains text-based Power BI Project (PBIP) packages for all four portfolio projects. The standalone repositories remain the canonical authoring sources; synchronize changes deliberately and record the source commit used.

| Project | PBIP entry point | Tracked package | Canonical source |
|---|---|---:|---|
| Climate Risk & Business Impact | [ClimateRisk.pbip](01_climate_risk_business_impact/ClimateRisk.pbip) | 42 files | [Standalone repository](https://github.com/BrianSagini/climate-risk-business-impact-analyzer/tree/master/powerbi) |
| Dark Store Intelligence | [DarkStoreIntelligence.pbip](02_dark_store_intelligence/DarkStoreIntelligence.pbip) | 44 files | [Standalone repository](https://github.com/BrianSagini/dark-store-intelligence-dashboard/tree/master/powerbi) |
| AI Hiring Bias Detector | [HiringBiasDetector.pbip](03_ai_hiring_bias_detector/HiringBiasDetector.pbip) | 28 files | [Standalone repository](https://github.com/BrianSagini/ai-hiring-bias-detector/tree/master/powerbi) |
| Fraud Pattern Evolution | [FraudPatternEvolution.pbip](04_fraud_pattern_evolution/FraudPatternEvolution.pbip) | 26 files | [Standalone repository](https://github.com/BrianSagini/fraud-pattern-evolution-tracker/tree/master/powerbi) |

## Source snapshots used for restoration

- Climate Risk & Business Impact: `4bc99ced619538ff43957c96d6289c2dc345348e`
- Dark Store Intelligence: `80f354cf7e7391eb741047968a6a3cc51593fda1`

These identifiers record the standalone repository commits inspected during restoration. The report folders were copied as text assets, preserving relative paths, visuals, themes, report definitions, semantic-model definitions, and TMDL tables.

## Validation status

- All four root `.pbip` files are tracked in this repository.
- Climate Risk and Dark Store report/semantic-model file trees were restored from their standalone source repositories.
- Relative report-to-semantic-model paths were checked in the restored `definition.pbir` files.
- **Power BI Desktop validation remains outstanding.** This environment cannot certify that every report opens, refreshes, and renders correctly in Power BI Desktop. Do not describe the packages as Desktop-verified until that check is completed.

## Safe synchronization procedure

1. Treat the standalone project repository as the canonical authoring source.
2. Copy the complete report folder, semantic model folder, and root `.pbip` file together.
3. Preserve relative paths and all theme, report definition, visual, model, culture, relationship, and TMDL files.
4. Record the source commit SHA in this document.
5. Validate the package in Power BI Desktop, including model connection, data-source configuration, page rendering, and visuals.
6. Do not copy credentials, local caches, `.pbix` binaries, or machine-specific connection settings.
