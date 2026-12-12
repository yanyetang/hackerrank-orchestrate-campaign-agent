import csv
import json

import pytest

from agent.csv_out import HEADER, plan_to_row, write_csv

PLAN = {
    "allocations": [{"ad_variant_id": "ad_12", "scope": {"scope_id": "scope_110"}, "allocation_usd": 55}],
    "unallocated_budget_usd": 125.0,
    "decision_metrics": [], "creative_recommendations": [{"ad_variant_id": None, "element": "headline",
                                                         "proposed_change": "Say “Order ahead” – first"}],
    "comparisons": [], "evidence_refs": [{"source_id": "case_01", "detail": "budget"}],
    "rationale": 'Use Boston text, "cheaper" video fails.\nKeep $125.',
}


def test_round_trip_preserves_text_and_json(tmp_path):
    out = tmp_path / "out.csv"
    write_csv([plan_to_row("case_01", PLAN, 180)], out, ["case_01"])
    raw = out.read_bytes()
    assert b"\r" not in raw
    assert raw.count(b"\n") == 2
    with open(out, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert list(rows[0].keys()) == HEADER
    assert rows[0]["rationale"] == 'Use Boston text, "cheaper" video fails. Keep $125.'  # one line per record
    assert json.loads(rows[0]["creative_recommendations_json"]) == PLAN["creative_recommendations"]
    assert rows[0]["allocations_json"] == '[{"ad_variant_id":"ad_12","scope":{"scope_id":"scope_110"},"allocation_usd":55}]'
    assert rows[0]["unallocated_budget_usd"] == "125"


def test_missing_case_raises(tmp_path):
    with pytest.raises(ValueError):
        write_csv([plan_to_row("case_01", PLAN, 180)], tmp_path / "o.csv", ["case_01", "case_02"])


def test_no_plan_fallback_keeps_budget():
    row = plan_to_row("case_09", None, 150)
    assert row["unallocated_budget_usd"] == 150
    assert row["allocations_json"] == "[]" and row["evidence_refs_json"] == "[]"
    assert row["rationale"]
