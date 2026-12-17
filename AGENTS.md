# AGENTS.md — Data Analytics Projects & Dashboards

## First reads
Read root README.md, Makefile, docker-compose.yml, requirements.txt, pytest.ini and docs/. Then read the README and source scripts for the specific project under projects/.

## Project map
Five separate analytics cases:
- 01_marketing_analytics/: UCI Online Shoppers purchasing-intention analysis.
- 02_ecommerce_analytics/: UCI Online Retail II transaction/return analysis.
- 03_cis_macro_analytics/: World Bank country/year indicators.
- customer-retention-analytics/: public UCI Online Retail retention/RFM case.
- subscription-revenue-analytics/: synthetic subscription events and PostgreSQL MRR/ARR/revenue bridge.

Root Docker/Make targets cover the first three pipelines; the latter projects may define their own dependency and run instructions.

## Rules
- Do not commit downloaded source datasets, raw customer rows or generated outputs unless explicitly documented and licensed.
- Record source URL, retrieval time, dataset version, checksum and cleaning steps for every external dataset.
- Distinguish public real datasets from synthetic fixtures and synthetic subscription models.
- Keep currency, timezone, tax, refund and event-date semantics explicit.
- Define KPI formulas and denominators before comparing metrics.
- Do not claim causal effects from descriptive correlation or small convenience samples.
- Validate row counts, uniqueness, nulls, ranges, referential integrity and aggregate reconciliation.
- Avoid leaking row-level data in public reports; publish only approved aggregate outputs.
- Keep reproducibility: fixed seeds, pinned or bounded dependencies, deterministic scripts and output manifests.

## Commands
Python 3.11+. Root commands and Docker/Make targets are listed in README.md; use them rather than inventing project commands. Run pytest -q for root tests and project-specific checks from each child README.

## Definition of done
Source provenance, cleaning, metrics, quality checks, tests, outputs and limitations are documented and reproducible.
