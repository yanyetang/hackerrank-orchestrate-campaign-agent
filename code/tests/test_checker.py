import json

from conftest import make_ctx

from agent.checker import check_plan, retrieved_ids_from
from agent.tools import run_tool

CTX = make_ctx("case_01", sample=True)  # budget 180, uninstall rate <= 10


def retrieved():
    blocks = []
    for name, args in [("list_scopes", {}), ("get_delivery_metrics", {}), ("list_ab_tests", {}),
                       ("get_video_segments", {"delivery_id": "delivery_03"})]:
        blocks += run_tool(CTX, name, args)
    return retrieved_ids_from(blocks)


def plan(allocs, unallocated, refs=None):
    return {
        "allocations": [{"ad_variant_id": a, "scope": {"scope_id": s}, "allocation_usd": v} for a, s, v in allocs],
        "unallocated_budget_usd": unallocated,
        "decision_metrics": [{"ad_variant_id": "ad_12", "scope": {"scope_id": "scope_110"},
                              "primary": {"name": "cost_per_outcome", "value": 9.0, "unit": "USD", "status": "confirmed"},
                              "secondary": {"name": "seven_day_uninstall_rate", "value": 4.0, "unit": "percent",
                                            "status": "confirmed", "operator": "<=", "limit": 10, "meets_limit": True}}],
        "creative_recommendations": [],
        "comparisons": [],
        "evidence_refs": refs or [{"source_id": "case_01", "detail": "budget"},
                                  {"source_id": "ad-limit_01", "detail": "Boston text capped at $55"}],
        "rationale": "x",
    }


WORKED = [("ad_12", "scope_110", 55), ("ad_13", "scope_29", 110)]


def test_worked_answer_passes():
    assert check_plan(CTX, plan(WORKED, 15), retrieved()) == []


def test_ad_limit_exceeded():
    errors = check_plan(CTX, plan([("ad_12", "scope_110", 60), ("ad_13", "scope_29", 110)], 10), retrieved())
    assert any("ad-limit_01" in e for e in errors)


def test_secondary_limit_failure():
    errors = check_plan(CTX, plan([("ad_13", "scope_110", 70)], 110), retrieved())
    assert any("seven_day_uninstall_rate" in e for e in errors)


def test_budget_does_not_reconcile():
    errors = check_plan(CTX, plan([("ad_12", "scope_110", 55), ("ad_13", "scope_29", 110)], 0), retrieved())
    assert any("budget" in e.lower() for e in errors)


def test_scope_cap_exceeded():
    errors = check_plan(CTX, plan([("ad_13", "scope_29", 120)], 60), retrieved())
    assert any("scope_29" in e and "cap" in e for e in errors)


def test_other_case_scope_rejected():
    errors = check_plan(CTX, plan([("ad_13", "scope_40", 50)], 130), retrieved())
    assert any("scope_40" in e for e in errors)


def test_other_campaign_ad_rejected():
    errors = check_plan(CTX, plan([("ad_01", "scope_29", 50)], 130), retrieved())
    assert any("ad_01" in e for e in errors)


def test_non_integer_allocation_rejected():
    errors = check_plan(CTX, plan([("ad_13", "scope_29", 50.5)], 129.5), retrieved())
    assert any("whole" in e for e in errors)


def test_future_report_citation_rejected():
    refs = [{"source_id": "secondary-report_05", "detail": "Seattle text settled"}]
    errors = check_plan(CTX, plan(WORKED, 15, refs), retrieved())
    assert any("secondary-report_05" in e for e in errors)


def test_malformed_metrics_rejected():
    p = plan(WORKED, 15)
    p["decision_metrics"] = [{"ad_variant_id": "ad_12"}]
    assert check_plan(CTX, p, retrieved())


def test_retrieved_ids_parse_tool_text():
    ids = retrieved_ids_from([{"type": "text", "text": json.dumps({"x": "outcome-report_02", "y": ["ab-test_01"]})}])
    assert {"outcome-report_02", "ab-test_01"} <= ids


def test_stringified_lists_are_decoded():
    from agent.checker import normalize_plan

    p = plan(WORKED, 15)
    p["evidence_refs"] = json.dumps(p["evidence_refs"])
    p["comparisons"] = "[]"
    fixed = normalize_plan(p)
    assert isinstance(fixed["evidence_refs"], list) and fixed["comparisons"] == []
    assert check_plan(CTX, fixed, retrieved()) == []


def test_unparseable_string_left_for_checker():
    from agent.checker import normalize_plan

    p = plan(WORKED, 15)
    p["evidence_refs"] = "not json"
    assert check_plan(CTX, normalize_plan(p), retrieved())


def test_missing_field_says_missing():
    p = plan(WORKED, 15)
    del p["comparisons"]
    errors = check_plan(CTX, p, retrieved())
    assert any("comparisons is missing" in e for e in errors)


def test_broken_stringified_list_recovers_all_objects():
    from agent.checker import normalize_plan

    p = plan(WORKED, 15)
    p["evidence_refs"] = '[{"source_id": "case_01", "detail": "a"}], {"source_id": "ad-limit_01", "detail": "b"}]'
    fixed = normalize_plan(p)
    assert [r["source_id"] for r in fixed["evidence_refs"]] == ["case_01", "ad-limit_01"]


def test_fields_spilled_into_a_string_are_restored():
    from agent.checker import normalize_plan

    p = plan(WORKED, 15)
    del p["rationale"]
    p["evidence_refs"] = '[{"source_id": "case_01", "detail": "a"}],"rationale":"Use Boston text."}'
    fixed = normalize_plan(p)
    assert fixed["evidence_refs"] == [{"source_id": "case_01", "detail": "a"}]
    assert fixed["rationale"] == "Use Boston text."
