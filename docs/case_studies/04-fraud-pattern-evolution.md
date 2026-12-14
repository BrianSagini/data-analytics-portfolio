# Fraud Pattern Evolution Tracker

[← Read the full project guide](../../projects/04_fraud_pattern_evolution/README.md)

## Executive summary

A financial-crime analytics demonstration combining graph-based relationship analysis, unsupervised anomaly detection and explainable alert rules. It uses fully synthetic transactions with known injected fraud labels, allowing the model output to be evaluated against generated ground truth.

## Business question

How can transaction anomalies and shared account infrastructure be combined to surface potentially connected activity for human investigation?

## Data and provenance

- The dataset is 100% synthetic.
- The generator creates approximately 5,000 accounts and 149,648 transactions across 12 months in the documented build.
- Fifteen synthetic fraud rings are injected, with accounts sharing device or IP identifiers and exhibiting burst-like transaction patterns.
- A small background fraud rate is also generated.
- The synthetic generator provides the ground-truth labels used for evaluation.

## Analytical workflow

1. Generate synthetic accounts and transactions with explicit ground-truth labels.
2. Validate and load the records into PostgreSQL.
3. Build account relationship graphs from shared device and IP identifiers.
4. Calculate connected-component metrics and candidate ring indicators.
5. Apply an Isolation Forest to transaction amount, account-level amount z-score and hour-of-day features.
6. Evaluate anomaly scores against synthetic labels.
7. Generate rule-based alerts with plain-language reasons, then publish trends and alert views.

## Historical model results

The documented build dated 12 September 2026 reported:

| Measure | Historical result |
|---|---:|
| Synthetic transactions | 149,648 |
| Synthetic fraudulent transactions | 1,115 (0.75%) |
| ROC-AUC | 0.93 |
| Recall | 0.78 |
| Precision | 0.12 |
| F1 score | 0.20 |

These are historical results from one synthetic data generation and evaluation run, not independently reproduced results from the current branch. The low precision is material: at the selected threshold, many alerts are false positives and would require investigation capacity and threshold calibration.

## Decision-support value

The project demonstrates a combined signal approach: graph relationships can highlight connected account clusters, while anomaly scoring identifies unusual transaction behaviour. The resulting alerts are intended to support prioritisation for human review, not to make final fraud determinations.

## Limitations and responsible interpretation

- Synthetic fraud patterns do not represent the full diversity of real financial crime.
- Shared device/IP infrastructure is a simplifying assumption; sophisticated networks may not reuse identifiers.
- The model's features and performance may not generalise to real transactions.
- Precision is low at the documented threshold; operational use would require calibration against representative labelled data and review-capacity constraints.
- The project is a methodology demonstration, not a production fraud detection system.

## Reproducibility

See [data sources](../data_sources.md), [methodology and limitations](../methodology_fraud_pattern.md), the pipeline at `projects/04_fraud_pattern_evolution/pipeline.py`, and the [Power BI package](../../powerbi/04_fraud_pattern_evolution/FraudPatternEvolution.pbip).
