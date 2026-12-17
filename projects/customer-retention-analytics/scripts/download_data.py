from __future__ import annotations

import argparse
import shutil
import tempfile
import urllib.request
import zipfile
from pathlib import Path

DATA_URL = "https://archive.ics.uci.edu/static/public/352/online-retail.zip"
DEFAULT_DESTINATION = Path(__file__).resolve().parents[1] / "data" / "raw" / "Online Retail.xlsx"


def _is_valid_workbook(path: Path) -> bool:
    """Check that the cached file is a readable XLSX container, not just non-empty."""
    try:
        with zipfile.ZipFile(path) as workbook:
            names = set(workbook.namelist())
            return (
                workbook.testzip() is None
                and "[Content_Types].xml" in names
                and "xl/workbook.xml" in names
            )
    except (OSError, zipfile.BadZipFile):
        return False


def download(destination: Path = DEFAULT_DESTINATION, force: bool = False) -> Path:
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists() and not force and _is_valid_workbook(destination):
        print("Dataset already exists:", destination)
        return destination

    archive_path: Path | None = None
    workbook_path: Path | None = None
    request = urllib.request.Request(
        DATA_URL,
        headers={"User-Agent": "customer-retention-analytics/1.0"},
    )

    try:
        with tempfile.NamedTemporaryFile(
            prefix=destination.name + ".",
            suffix=".zip.part",
            dir=destination.parent,
            delete=False,
        ) as temporary_archive:
            archive_path = Path(temporary_archive.name)
            print("Downloading the UCI Online Retail dataset...")
            with urllib.request.urlopen(request, timeout=90) as response:
                shutil.copyfileobj(response, temporary_archive)

        with zipfile.ZipFile(archive_path) as zipped:
            corrupt_member = zipped.testzip()
            if corrupt_member is not None:
                raise ValueError(f"UCI archive failed CRC validation: {corrupt_member}")

            workbook_member = next(
                (
                    name for name in zipped.namelist()
                    if not name.endswith("/")
                    and Path(name).name.lower() == "online retail.xlsx"
                ),
                None,
            )
            if workbook_member is None:
                raise FileNotFoundError(
                    "Online Retail.xlsx was not found inside the UCI archive."
                )

            with tempfile.NamedTemporaryFile(
                prefix=destination.name + ".",
                suffix=".part",
                dir=destination.parent,
                delete=False,
            ) as temporary_workbook:
                workbook_path = Path(temporary_workbook.name)
                with zipped.open(workbook_member) as source:
                    shutil.copyfileobj(source, temporary_workbook)

        if not _is_valid_workbook(workbook_path):
            raise ValueError("The downloaded Online Retail workbook is not a valid XLSX file.")

        # Atomic replacement prevents an interrupted download from corrupting a
        # previously valid local workbook.
        workbook_path.replace(destination)
        workbook_path = None
    finally:
        if archive_path is not None:
            archive_path.unlink(missing_ok=True)
        if workbook_path is not None:
            workbook_path.unlink(missing_ok=True)

    print("Saved dataset:", destination)
    return destination


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download the UCI Online Retail workbook.")
    parser.add_argument("--force", action="store_true", help="Download again even if the workbook exists.")
    args = parser.parse_args()
    download(force=args.force)
