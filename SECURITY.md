# Security Policy

Report suspected vulnerabilities privately through GitHub's security reporting feature when enabled. Do not publish credentials, private datasets, row-level customer data or unredacted source extracts in public issues.

Data handling requirements:
- Do not commit downloaded source datasets, raw customer rows or generated outputs unless explicitly documented and licensed.
- Publish aggregate, approved reports only; never expose row-level private data.
- Keep secrets out of notebooks, scripts, SQL files, environment examples and logs.
- Distinguish public real datasets from synthetic fixtures and synthetic subscription models.
- Preserve source provenance and document any data transformations or sampling.
