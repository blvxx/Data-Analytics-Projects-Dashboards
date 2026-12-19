#!/usr/bin/env python3
"""Write a small JUnit XML record for a completed CI quality gate.

The report represents one aggregate pipeline validation case. It does not claim
to count individual SQL or data-quality assertions.
"""
from __future__ import annotations

import argparse
import xml.etree.ElementTree as ET
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--suite", required=True)
    parser.add_argument("--test-name", required=True)
    parser.add_argument("--outcome", choices=("success", "failure", "cancelled", "skipped"), required=True)
    args = parser.parse_args()

    failed = args.outcome != "success"
    suite = ET.Element(
        "testsuite",
        {
            "name": args.suite,
            "tests": "1",
            "failures": "1" if failed else "0",
            "errors": "0",
            "skipped": "0",
            "time": "0",
        },
    )
    case = ET.SubElement(
        suite,
        "testcase",
        {"classname": args.suite, "name": args.test_name, "time": "0"},
    )
    if failed:
        failure = ET.SubElement(case, "failure", {"message": f"CI gate outcome: {args.outcome}"})
        failure.text = "The pipeline validation step did not complete successfully."

    args.output.parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(suite).write(args.output, encoding="utf-8", xml_declaration=True)
    print(f"Wrote JUnit gate report: {args.output} (outcome={args.outcome})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
