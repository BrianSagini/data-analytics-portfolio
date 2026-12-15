# Dark Store Intelligence

[← Read the full project guide](../../projects/02_dark_store_intelligence/README.md)

## Executive summary

A retail and fulfilment analytics prototype using real historical online retail transactions, enriched with a synthetic dark-store network and inventory simulation. It explores how sales activity can be translated into store-level operational and profitability indicators while keeping observed facts separate from simulated assumptions.

## Business question

What operational and commercial patterns can be explored when transaction demand is analysed through a hypothetical multi-store fulfilment network?

## Data and provenance

- **Real observations:** UCI Online Retail II, using the 2010–2011 sheet. The source contains approximately 541,000 transaction line items from a UK-based online retailer.
- **Cleaning:** cancelled invoices and non-positive quantity or price rows are excluded.
- **Synthetic dimensions:** store assignments, store metadata, inventory snapshots and cost assumptions are generated for demonstration. The source dataset does not contain a real dark-store network or inventory history.

## Analytical workflow

1. Retrieve and clean the UCI transaction dataset.
2. Validate transaction fields and load product, order and order-item records.
3. Assign orders to a hypothetical six-location fulfilment network using customer/country rules.
4. Simulate inventory snapshots for selected high-volume products.
5. Calculate daily store metrics, inventory indicators, profitability estimates and cross-store demand correlations.
6. Publish analytical views for Streamlit and Power BI reporting.

## Analytical outputs

- Daily revenue, order and unit metrics by synthetic store.
- Inventory coverage, days of supply, turnover and restock-triggered stockout proxies.
- Monthly profitability estimates using illustrative cost assumptions.
- Weekly revenue correlations between stores.

## Decision-support value

The project demonstrates how a transaction dataset can be transformed into operational measures that a retail team might use to explore demand patterns, compare hypothetical fulfilment locations and identify questions for a real inventory or network optimisation study.

## Limitations and responsible interpretation

- The underlying transaction data is real, but the stores, inventory and cost assumptions are synthetic.
- Store assignment is deterministic and non-overlapping; cross-store correlation is not proof of cannibalisation.
- Inventory is simulated with a simplified restock-to-par rule and does not model real supplier lead times or constraints.
- COGS at 42% of revenue and operating expense at $4/sqft/month are illustrative assumptions, not actual retailer financials.
- The project does not represent the actual store network or financial performance of the source retailer.

## Reproducibility

See [data sources](../data_sources.md), [methodology and limitations](../methodology_dark_store.md), the pipeline at `projects/02_dark_store_intelligence/pipeline.py`, and the [Power BI package](../../powerbi/02_dark_store_intelligence/DarkStoreIntelligence.pbip).
