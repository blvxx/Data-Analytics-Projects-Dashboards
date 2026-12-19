# Copilot Instructions — Data Analytics Projects & Dashboards

Read AGENTS.md, root README.md and the selected project's README/source docs before editing. The repository has five distinct analytics cases with separate data, metrics and commands.

## Data and metric contracts
- Preserve dataset provenance: source URL, retrieval time, version/checksum and transformation steps.
- Never commit downloaded raw datasets or row-level customer records unless license and privacy have been explicitly reviewed.
- Keep public reports aggregate-only and avoid leaking row-level data.
- Distinguish public real datasets, synthetic test fixtures and synthetic business models.
- Define KPI formula, denominator, date/time semantics, currency, return/refund treatment and cohort rules explicitly.
- Do not infer causation from descriptive statistics or correlation.
- Validate row counts, uniqueness, nulls, ranges, referential integrity and aggregate reconciliation.
- Keep reproducibility: fixed seeds, bounded/pinned dependencies and deterministic outputs.

## Verification
Use project-specific commands from the relevant README. Root tests do not automatically prove every child pipeline. Update methodology and data dictionaries when business meaning changes.
