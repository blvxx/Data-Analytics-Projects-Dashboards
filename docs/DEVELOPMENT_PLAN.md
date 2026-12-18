# Data Analytics Projects & Dashboards — development plan

**Plan date:** 2026-12-18

## P0 — reproducible project inventory
- [ ] Map every project to source, download script, dependency set, run command, tests and output folder.
- [ ] Ensure data-refresh manifest records retrieval time, source URL, data checksum and repository commit.
- [ ] Separate CI fixtures from downloaded public datasets.
- [ ] Make root README state which projects are covered by root Docker/Make targets.

## P1 — metric and data quality contracts
- [ ] Add explicit metric definitions and denominators for conversion, net sales, RFM, cohort retention, MRR and churn.
- [ ] Add Python/SQL parity checks for shared KPI formulas.
- [x] Mark incomplete cohort follow-up periods as missing rather than zero and test that weighted month-1 retention includes only mature cohorts.
- [x] Reconcile channel/region MRR to monthly ending MRR and bound active cohort counts in PostgreSQL quality checks.
- [ ] Expand null, duplicate, refund, timezone and outlier tests.
- [ ] Add reconciliation from source totals to cleaned/aggregated outputs.

## P2 — freshness and reporting
- [ ] Add a dashboard freshness label driven by the data-refresh manifest.
- [ ] Ensure public outputs use approved aggregates only.
- [ ] Add a clear “data vintage” and source caveat to each dashboard.
- [ ] Define a manual refresh fallback for source API outages.

## P3 — analysis quality
- [ ] Add uncertainty/limitations notes and avoid causal wording without a suitable design.
- [ ] Compare cohorts/segments with appropriate statistical checks where justified.
- [ ] Document reproducible environment, random seeds and package versions.

**Definition of done:** each metric is traceable to source rows, transformations and tested definitions; published dashboards show data freshness and limitations.
