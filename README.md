# Order-to-Cash Process Analysis

A Business Analyst case study analysing the order-to-cash lifecycle using a synthetic order-level dataset. Demonstrates process mapping, KPI definition, exception analysis, SQL reporting and recommendations.

> All records are synthetic and illustrative, not a benchmark for a real organisation.

## Business questions
Where do orders spend time? How many payments are late or disputed? Which customer segments have open items? Which hand-offs and controls should be reviewed?

## Lifecycle
Order received → validation → fulfilment → invoice issued → payment received → cash application / closure.

## Deliverables
- [Synthetic O2C transaction dataset](data/o2c_transactions.csv) — sample order, invoice, payment and dispute records for analysis.
- [Python analysis script](src/analyze_o2c.py) — calculates key order-to-cash performance metrics.
- [SQL analysis queries](sql/o2c_analysis.sql) — reusable queries for operational reporting.
- [Process map and findings](docs/process-map-and-findings.md) — lifecycle overview, KPI definitions, observations and improvement recommendations.
- [UAT test cases](docs/uat-test-cases.md) — test scenarios to validate reporting logic and expected results.

## Run
```bash
python -m pip install pandas
python src/analyze_o2c.py
```

## KPIs
Order-to-invoice days, invoice-to-payment days, end-to-end cycle time, paid-late rate, dispute rate and open order value proxy.

## Limitations
Small synthetic sample. Open order value is not an accounting receivables balance; this is not a validated DSO or revenue-recognition analysis. Reconcile definitions and totals to source systems before operational use.
