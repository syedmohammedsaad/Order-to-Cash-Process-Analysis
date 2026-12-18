# Order-to-Cash Process Analysis

A Business Analyst case study analysing the order-to-cash lifecycle using a synthetic order-level dataset. Demonstrates process mapping, KPI definition, exception analysis, SQL reporting and recommendations.

> All records are synthetic and illustrative, not a benchmark for a real organisation.

## Business questions
Where do orders spend time? How many payments are late or disputed? Which customer segments have open items? Which hand-offs and controls should be reviewed?

## Lifecycle
Order received → validation → fulfilment → invoice issued → payment received → cash application / closure.

## Files
- `data/o2c_transactions.csv` — sample synthetic records.
- `src/analyze_o2c.py` — Python KPI calculations.
- `sql/o2c_analysis.sql` — reporting queries.
- `docs/process-map-and-findings.md` — process, KPI definitions and recommendations.
- `docs/uat-test-cases.md` — reporting test scenarios.

## Run
```bash
python -m pip install pandas
python src/analyze_o2c.py
```

## Business Analyst project metadata

**Short description:** End-to-end Order-to-Cash business analysis using synthetic data, Python and SQL. Explore process mapping, cycle time, late payments, disputes, KPIs, UAT and improvement recommendations.

**Suggested GitHub topics:** `business-analysis`, `order-to-cash`, `o2c`, `process-analysis`, `process-improvement`, `sql`, `python`, `pandas`, `kpi-analysis`, `accounts-receivable`, `uat`, `business-analyst`

## 
## KPIs
Order-to-invoice days, invoice-to-payment days, end-to-end cycle time, paid-late rate, dispute rate and open order value proxy.

## Limitations
Small synthetic sample. Open order value is not an accounting receivables balance; this is not a validated DSO or revenue-recognition analysis. Reconcile definitions and totals to source systems before operational use.
