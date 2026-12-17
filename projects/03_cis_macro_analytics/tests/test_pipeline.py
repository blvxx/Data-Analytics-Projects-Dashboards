import importlib.util
from pathlib import Path

import pandas as pd
import pytest

PROJECT_DIR = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("macro_pipeline", PROJECT_DIR / "pipeline.py")
macro_pipeline = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(macro_pipeline)


def test_parse_api_payload_preserves_null_observations():
    payload = [
        {"page": 1, "pages": 1, "total": 2},
        [
            {
                "country": {"id": "KAZ", "value": "Kazakhstan"},
                "date": "2020",
                "indicator": {"id": "IT.NET.USER.ZS", "value": "Individuals using the Internet (% of population)"},
                "value": 85.9,
            },
            {
                "country": {"id": "KAZ", "value": "Kazakhstan"},
                "date": "2019",
                "indicator": {"id": "IT.NET.USER.ZS", "value": "Individuals using the Internet (% of population)"},
                "value": None,
            },
        ],
    ]
    rows = macro_pipeline.parse_api_payload(payload, "IT.NET.USER.ZS")
    assert rows[0]["country_code"] == "KAZ"
    assert rows[0]["value"] == 85.9
    assert rows[1]["value"] is None
    assert rows[1]["country_code"] == "KAZ"


def test_iso2_country_codes_are_normalized_when_iso3_is_not_provided():
    payload = [
        {"page": 1, "pages": 1, "total": 1},
        [{
            "country": {"id": "RU", "value": "Russian Federation"},
            "countryiso3code": "",
            "date": "2022",
            "indicator": {"id": "IT.NET.USER.ZS", "value": "Internet users"},
            "value": 89.0,
        }],
    ]
    row = macro_pipeline.parse_api_payload(payload, "IT.NET.USER.ZS")[0]
    assert row["country_code"] == "RUS"


def test_panel_builds_full_country_year_grid_without_imputation():
    observations = pd.DataFrame([
        {
            "country_code": "RUS", "country_name": "Russian Federation",
            "year": 2020, "indicator_code": "IT.NET.USER.ZS",
            "indicator_name": "Internet users", "value": 85.0,
        }
    ])
    panel = macro_pipeline.build_panel(observations, 2020, 2021)
    assert len(panel) == len(macro_pipeline.COUNTRIES) * 2
    assert panel["internet_users_pct"].dtype.kind in "fi"
    russia_2020 = panel.loc[
        panel["country_code"].eq("RUS") & panel["year"].eq(2020)
    ].iloc[0]
    russia_2021 = panel.loc[
        panel["country_code"].eq("RUS") & panel["year"].eq(2021)
    ].iloc[0]
    assert russia_2020["internet_users_pct"] == 85.0
    assert pd.isna(russia_2021["internet_users_pct"])


def test_trends_use_first_and_last_non_null_observations():
    observations = pd.DataFrame([
        {"country_code": "ARM", "country_name": "Armenia", "year": 2018,
         "indicator_code": "X", "indicator_name": "Example", "value": 10.0},
        {"country_code": "ARM", "country_name": "Armenia", "year": 2019,
         "indicator_code": "X", "indicator_name": "Example", "value": None},
        {"country_code": "ARM", "country_name": "Armenia", "year": 2020,
         "indicator_code": "X", "indicator_name": "Example", "value": 14.0},
    ])
    trend = macro_pipeline.calculate_trends(observations).iloc[0]
    assert trend["first_year"] == 2018
    assert trend["last_year"] == 2020
    assert trend["absolute_change"] == 4.0
    assert abs(trend["relative_change_pct"] - 40.0) < 1e-10


def test_relative_change_is_not_reported_for_negative_baseline():
    observations = pd.DataFrame([
        {"country_code": "ARM", "country_name": "Armenia", "year": 2000,
         "indicator_code": "FP.CPI.TOTL.ZG", "indicator_name": "Inflation", "value": -0.79},
        {"country_code": "ARM", "country_name": "Armenia", "year": 2024,
         "indicator_code": "FP.CPI.TOTL.ZG", "indicator_name": "Inflation", "value": 0.27},
    ])
    trend = macro_pipeline.calculate_trends(observations).iloc[0]
    assert pd.isna(trend["relative_change_pct"])


def test_panel_preserves_expected_indicators_when_source_has_no_rows():
    panel = macro_pipeline.build_panel(pd.DataFrame(), 2021, 2021)
    for column in macro_pipeline.INDICATORS.values():
        assert column in panel.columns
        assert panel[column].isna().all()


def test_duplicate_country_year_indicator_key_is_rejected():
    observations = pd.DataFrame([
        {"country_code": "RUS", "country_name": "Russian Federation", "year": 2020,
         "indicator_code": "IT.NET.USER.ZS", "indicator_name": "Internet users", "value": 85.0},
        {"country_code": "RUS", "country_name": "Russian Federation", "year": 2020,
         "indicator_code": "IT.NET.USER.ZS", "indicator_name": "Internet users", "value": 85.0},
    ])
    try:
        macro_pipeline.build_panel(observations, 2020, 2020)
    except ValueError as exc:
        assert "Duplicate" in str(exc)
    else:
        raise AssertionError("Duplicate keys should be rejected")


def test_world_bank_retry_policy_covers_transient_gateway_errors():
    policy = macro_pipeline.build_world_bank_retry_policy()
    assert policy.total == 8
    assert policy.connect == 5
    assert policy.read == 5
    assert policy.status == 8
    assert {429, 500, 502, 503, 504}.issubset(policy.status_forcelist)
    assert policy.allowed_methods == frozenset({"GET"})
    assert policy.respect_retry_after_header is True



def test_parse_api_payload_rejects_malformed_observation_shapes():
    metadata = {"page": 1, "pages": 1, "total": 1}
    with pytest.raises(ValueError, match="not an object"):
        macro_pipeline.parse_api_payload([metadata, ["bad row"]], "IT.NET.USER.ZS")

    with pytest.raises(ValueError, match="invalid year"):
        macro_pipeline.parse_api_payload(
            [metadata, [{
                "country": {"id": "KAZ", "value": "Kazakhstan"},
                "date": "unknown",
                "indicator": {"value": "Internet users"},
                "value": 85.0,
            }]],
            "IT.NET.USER.ZS",
        )

    with pytest.raises(ValueError, match="non-numeric"):
        macro_pipeline.parse_api_payload(
            [metadata, [{
                "country": {"id": "KAZ", "value": "Kazakhstan"},
                "date": "2020",
                "indicator": {"value": "Internet users"},
                "value": "not-a-number",
            }]],
            "IT.NET.USER.ZS",
        )


def test_fetch_indicator_validates_pages_and_closes_session_on_failure(monkeypatch):
    class Response:
        def raise_for_status(self):
            return None

        def json(self):
            return [{"page": 1, "pages": 0, "total": 0}, []]

    class Session:
        closed = False

        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, traceback):
            self.closed = True

        def mount(self, prefix, adapter):
            self.mounted = prefix

        def get(self, *args, **kwargs):
            return Response()

    session = Session()
    monkeypatch.setattr(macro_pipeline.requests, "Session", lambda: session)

    with pytest.raises(ValueError, match="inconsistent pagination"):
        macro_pipeline.fetch_indicator("IT.NET.USER.ZS", 2020, 2021)

    assert session.closed is True


def test_fetch_indicator_reads_all_pages_and_preserves_page_order(monkeypatch):
    class Response:
        def __init__(self, payload):
            self.payload = payload

        def raise_for_status(self):
            return None

        def json(self):
            return self.payload

    pages = [
        [
            {"page": 1, "pages": 2, "total": 2},
            [{
                "country": {"id": "KZ", "value": "Kazakhstan"},
                "countryiso3code": "",
                "date": "2020",
                "indicator": {"value": "Internet users"},
                "value": 85.0,
            }],
        ],
        [
            {"page": 2, "pages": 2, "total": 2},
            [{
                "country": {"id": "KZ", "value": "Kazakhstan"},
                "countryiso3code": "",
                "date": "2021",
                "indicator": {"value": "Internet users"},
                "value": None,
            }],
        ],
    ]

    class Session:
        def __init__(self):
            self.requested_pages = []
            self.closed = False

        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, traceback):
            self.closed = True

        def mount(self, prefix, adapter):
            return None

        def get(self, url, params, headers, timeout):
            self.requested_pages.append(params["page"])
            return Response(pages[params["page"] - 1])

    session = Session()
    monkeypatch.setattr(macro_pipeline.requests, "Session", lambda: session)

    rows, payloads = macro_pipeline.fetch_indicator("IT.NET.USER.ZS", 2020, 2021)

    assert session.requested_pages == [1, 2]
    assert session.closed is True
    assert len(payloads) == 2
    assert [row["year"] for row in rows] == [2020, 2021]
    assert [row["country_code"] for row in rows] == ["KAZ", "KAZ"]
    assert rows[1]["value"] is None


def test_fetch_indicator_rejects_invalid_input_without_network():
    with pytest.raises(ValueError, match="year range"):
        macro_pipeline.fetch_indicator("IT.NET.USER.ZS", 2025, 2024)
    with pytest.raises(ValueError, match="timeout"):
        macro_pipeline.fetch_indicator("IT.NET.USER.ZS", 2020, 2021, timeout=0)
    with pytest.raises(ValueError, match="Unsupported"):
        macro_pipeline.fetch_indicator("UNKNOWN", 2020, 2021)
