# Data Analytics Projects & Dashboards — project audit

**Audit date:** 2026-12-18

## Current shape
Five analytics cases using UCI public data, World Bank indicators and a synthetic subscription dataset. The repository has Docker Compose, Make targets, shared dependencies, pytest and published interactive dashboards.

## Strengths
- Projects cover marketing conversion, e-commerce, macro indicators, retention and subscription revenue.
- Source data is not committed; scripts download from declared providers.
- Mixes Python, pandas, SQL, DuckDB, PostgreSQL and Plotly.
- Includes quality checks, reconciliation, reproducible pipeline scripts and dashboard outputs.
- Customer-retention cohort metrics now distinguish a true zero-retention month from a month that has not elapsed; aggregate weighted month-1 retention excludes immature cohorts.
- Subscription Revenue adds channel/region MRR reconciliation and cohort-size bounds to the PostgreSQL quality gates.
- Customer-retention cohort metrics now distinguish a true zero-retention month from a month that has not elapsed; aggregate weighted month-1 retention excludes immature cohorts.
- Synthetic versus public dataset boundaries are disclosed.

## Gaps and risks
1. Root Docker/Make commands do not cover every child project equally; setup instructions need per-project mapping.
2. External data sources can change or become unavailable; freshness and checksum manifests must stay current.
3. KPI definitions can drift between Python, SQL and dashboards.
4. Public reports need a strict aggregate allowlist to prevent row-level data leakage.
5. Historical values and sample results must be tied to the exact dataset version and refresh date.

## Priority
Strengthen data provenance and metric contracts, then add a consistent project-level verification and refresh summary.
