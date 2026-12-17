from __future__ import annotations

import io
import importlib.util
import sys
import zipfile
from pathlib import Path

import pytest

PROJECT_DIR = Path(__file__).resolve().parents[1]
SCRIPT_PATH = PROJECT_DIR / "scripts" / "download_data.py"
SPEC = importlib.util.spec_from_file_location("customer_retention_download_data", SCRIPT_PATH)
download_module = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = download_module
SPEC.loader.exec_module(download_module)


def _xlsx_bytes() -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as workbook:
        workbook.writestr("[Content_Types].xml", "<Types/>")
        workbook.writestr("xl/workbook.xml", "<workbook/>")
    return buffer.getvalue()


def _uci_archive(workbook_bytes: bytes) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("Online Retail.xlsx", workbook_bytes)
    return buffer.getvalue()


def test_download_writes_a_valid_workbook_atomically(tmp_path, monkeypatch):
    payload = _uci_archive(_xlsx_bytes())
    monkeypatch.setattr(
        download_module.urllib.request,
        "urlopen",
        lambda request, timeout: io.BytesIO(payload),
    )
    destination = tmp_path / "Online Retail.xlsx"

    result = download_module.download(destination)

    assert result == destination
    assert download_module._is_valid_workbook(destination)
    assert not list(tmp_path.glob("*.part"))
    assert not list(tmp_path.glob("*.zip.part"))


def test_invalid_cached_workbook_is_not_reused(tmp_path, monkeypatch):
    payload = _uci_archive(_xlsx_bytes())
    destination = tmp_path / "Online Retail.xlsx"
    destination.write_text("not an xlsx", encoding="utf-8")
    monkeypatch.setattr(
        download_module.urllib.request,
        "urlopen",
        lambda request, timeout: io.BytesIO(payload),
    )

    download_module.download(destination)

    assert download_module._is_valid_workbook(destination)


def test_failed_forced_refresh_preserves_the_previous_valid_workbook(tmp_path, monkeypatch):
    destination = tmp_path / "Online Retail.xlsx"
    original = _xlsx_bytes()
    destination.write_bytes(original)

    def fail_download(request, timeout):
        raise OSError("network unavailable")

    monkeypatch.setattr(download_module.urllib.request, "urlopen", fail_download)

    with pytest.raises(OSError, match="network unavailable"):
        download_module.download(destination, force=True)

    assert destination.read_bytes() == original
    assert not list(tmp_path.glob("*.part"))
    assert not list(tmp_path.glob("*.zip.part"))


def test_download_rejects_an_archive_without_the_expected_workbook(tmp_path, monkeypatch):
    payload_buffer = io.BytesIO()
    with zipfile.ZipFile(payload_buffer, "w") as archive:
        archive.writestr("unexpected.csv", "a,b\n1,2\n")
    monkeypatch.setattr(
        download_module.urllib.request,
        "urlopen",
        lambda request, timeout: io.BytesIO(payload_buffer.getvalue()),
    )
    destination = tmp_path / "Online Retail.xlsx"

    with pytest.raises(FileNotFoundError, match="Online Retail.xlsx"):
        download_module.download(destination)

    assert not destination.exists()
    assert not list(tmp_path.glob("*.part"))
    assert not list(tmp_path.glob("*.zip.part"))
