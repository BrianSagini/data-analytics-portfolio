# AI Hiring Bias Detector

[← Read the full project guide](../../projects/03_ai_hiring_bias_detector/README.md)

## Executive summary

A responsible-AI audit demonstration that measures group-level differences in a simulated recruitment funnel. It uses synthetic candidates and deliberately injected selection disparities to demonstrate fairness metrics, funnel validation and interpretable model analysis.

## Business question

How can an organisation examine selection-rate disparities across recruitment stages and identify where further human, HR, statistical and legal review may be warranted?

## Data and provenance

- The dataset is 100% synthetic; no real applicant, employer or hiring data is used.
- The pipeline generates 20,000 synthetic candidates with generic placeholder group labels and qualification-related features.
- Bias is deliberately injected at selected funnel stages to create a known demonstration signal.

## Analytical workflow

1. Generate synthetic candidates and qualification signals.
2. Simulate progression through screening, interview, offer and hire stages.
3. Validate that funnel progression is monotonic.
4. Calculate selection rates and adverse-impact ratios for gender and ethnicity groupings.
5. Fit a logistic regression audit model and estimate coefficient confidence intervals using bootstrap resampling.
6. Publish group comparisons and funnel results through Streamlit and Power BI.

## Analytical outputs

- Stage-by-stage selection rates.
- Adverse-impact ratios using the four-fifths rule as a screening heuristic.
- Funnel progression and group comparison summaries.
- Interpretable associations from the audit model, with confidence intervals.

## Decision-support value

The prototype illustrates how a structured fairness audit can make selection-rate disparities visible and support a documented review process. It is an audit and monitoring demonstration—not an automated hiring tool.

## Ethical constraints and limitations

- The system does not rank, score or select real candidates.
- Synthetic group labels are placeholders and do not model any specific real population.
- Injected disparities are deliberately exaggerated to make the demonstration measurable.
- The four-fifths rule is a statistical screening heuristic, not a legal finding.
- Any real-world assessment requires suitable data governance, statistical expertise, HR review and legal review.
- This codebase must not be deployed to make decisions about real applicants without a comprehensive ethical and legal assessment.

## Reproducibility

See [data sources](../data_sources.md), [methodology and limitations](../methodology_hiring_bias.md), the pipeline at `projects/03_ai_hiring_bias_detector/pipeline.py`, and the [Power BI package](../../powerbi/03_ai_hiring_bias_detector/HiringBiasDetector.pbip).
