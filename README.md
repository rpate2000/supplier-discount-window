# Supplier Discount Window

**Business decision:** Which discounts should accounts payable fund before their deadlines without consuming protected cash? Under the baseline (10% modeled annual cost, no added approvals delay, $250,000 per day), 570 synthetic invoices use $1,248,759.10, for $14,716.80 net before excluded execution costs. Adding two approval days makes day 1 unfundable and reduces total net benefit to $11,773.44.

[Editable formula workbook](./Discount-Window.xlsx) · [Interactive demo](https://rpate2000.github.io/supplier-discount-window/)

![Five-day maturity calendar showing baseline funding and dollar benefit](./preview.svg)

## Data and method
The seed is 17012 plus zero-based week. The 6,000,000 distinct synthetic invoice facts have implicit primary key (zero-based week, draw index): 60 weeks × 100,000 independently drawn invoices. Department, face-value tier, discount-window day, term days, and approval-day evidence vary per invoice. Periodic approval congestion affects department 0 and quarter-end weeks. The grouped tables are lossless for this policy's evidence: department, face cents, cutoff day, discount basis points, days early, approval day, count. Generation audits cohort count and exact face-value parity independently against the invoice arrays for every week. Week 60 is the workbook subset; the browser includes twelve weeks of aggregates, not all raw rows.

Decision policy: defer invoices without approvals at cutoff or without positive benefit; each day rank by per-invoice net gain then cash outlay (both descending), fund whole invoices until cap minus reserve is exhausted, and do not recycle unused cash between days. Identical economics can be aggregated with no change in totals. Funding cost uses discounted outlay, simple annualized rates and 365 days, truncated to cents. This greedy prioritization is not an optimal knapsack or a forecast; supplier-specific execution risk, taxes, minimum bank balances, holidays, negotiated terms, and real counterparties are excluded.

## Reproduce
Requires Python 3.10+, NumPy, XlsxWriter, OpenPyXL. Run `python audit.py`, `python workbook.py`, and `python -m unittest -v`. Serve this directory locally, or open index.html. Six Python checks include approved counts, combined-policy exposure, 6M facts and workbook cached values/formula presence. `python browser_check.py` additionally requires Playwright and a working Chromium; it checks baseline, delay, combined reserve, reset, CSV and mobile/desktop widths. The executed Node check `node demo_model_check.cjs` confirms browser computation against independent Python evidence in four scenarios; it does not replace browser layout validation. The editable workbook's baseline display and formulas were checked programmatically. Excel/LibreOffice native recalculation was not run.

## Skills to evidence
| Skill | Evidence |
|---|---|
| Spreadsheet scenario modeling | Discount-Window.xlsx Model; five inputs, SUMIFS, ranked rows, daily cash constraints |
| Python, data profiling and reconciliation | audit.py full-corpus seeded generator and independent face-value reconciliation |
| Control design and analytical QA | test_project.py and browser_check.py |
| Banking / payment execution | Documented approval gates, maturity calendar and reserved cash controls |
| Decision visualization | index.html calendar, scoped controls, visible What changed? panel and CSV |
