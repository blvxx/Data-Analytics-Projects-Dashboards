from __future__ import annotations

import json
import os
from pathlib import Path

from scripts import build_site


def test_site_publishes_only_explicitly_allowlisted_customer_retention_outputs(
    tmp_path: Path, monkeypatch
) -> None:
    root = tmp_path / "repo"
    site = tmp_path / "site"
    monkeypatch.setattr(build_site, "ROOT", root)
    monkeypatch.setattr(build_site, "SITE", site)

    for project in build_site.PROJECTS:
        output = root / "projects" / str(project["slug"]) / "outputs"
        output.mkdir(parents=True)
        (output / "dashboard.html").write_text("<h1>Dashboard</h1>", encoding="utf-8")
        for filename in project["safe_outputs"]:
            (output / filename).write_text("aggregate", encoding="utf-8")

    for case in build_site.STATIC_CASES:
        source = root / "projects" / str(case["slug"])
        source.mkdir(parents=True)
        (source / "index.html").write_text("<h1>Case</h1>", encoding="utf-8")

    retention_case = next(
        case for case in build_site.STATIC_CASES
        if case["slug"] == "customer-retention-analytics"
    )
    generated = (
        root / "projects" / str(retention_case["slug"]) / "docs" / "generated"
    )
    generated.mkdir(parents=True)
    for filename in retention_case["safe_generated_outputs"]:
        (generated / filename).write_text("aggregate", encoding="utf-8")

    # Simulate both a future developer accidentally writing raw detail and a
    # stale file left by a previous broader publication policy.
    (generated / "customer_level_raw.csv").write_text(
        "customer_id,revenue\n123,99.00\n", encoding="utf-8"
    )
    stale = site / str(retention_case["slug"]) / "docs" / "generated"
    stale.mkdir(parents=True)
    (stale / "old_unapproved_export.csv").write_text("stale", encoding="utf-8")

    build_site.main()

    public_dir = stale
    published_names = {path.name for path in public_dir.iterdir()}
    assert published_names == set(retention_case["safe_generated_outputs"])
    assert not (public_dir / "customer_level_raw.csv").exists()
    assert not (public_dir / "old_unapproved_export.csv").exists()

    manifest = json.loads((site / "data-refresh.json").read_text(encoding="utf-8"))
    assert manifest["git_sha"] == os.getenv("GITHUB_SHA", "local")
    assert len(manifest["datasets"]) == 5
    assert (site / "index.html").is_file()
    assert (site / "subscription-revenue-analytics" / "index.html").is_file()
