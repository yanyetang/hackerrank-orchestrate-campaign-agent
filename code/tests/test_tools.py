import json

import pytest
from conftest import make_ctx

from agent.metrics import primary_metric
from agent.tools import TOOL_SCHEMAS, ToolError, delivery_rows, run_tool

CTX = make_ctx("case_01", sample=True)  # Starbucks, as_of 2026-06-05, budget 180


def payload(blocks):
    return json.loads(blocks[0]["text"])


def test_delivery_metrics_case01_boston():
    rows = {r["delivery_id"]: r for r in delivery_rows(CTX, scope_id="scope_110")}
    assert rows["delivery_01"]["primary"] == {"name": "cost_per_outcome", "value": 6.0, "unit": "USD", "status": "confirmed"}
    assert rows["delivery_02"]["primary"]["value"] == 9.0
    assert rows["delivery_01"]["secondary"]["value"] == 12.0
    assert rows["delivery_01"]["secondary"]["meets_limit"] is False
    assert rows["delivery_02"]["secondary"]["meets_limit"] is True


def test_delivery_metrics_hide_future_report():
    text = json.dumps(run_tool(CTX, "get_delivery_metrics", {"scope_id": "scope_29"}))
    assert "secondary-report_05" not in text
    assert "secondary-report_04" in text


def test_delivery_rows_only_this_case():
    assert {r["scope_id"] for r in delivery_rows(CTX)} == {"scope_29", "scope_110"}


def test_net_value_uses_request_terms():
    ctx = make_ctx("case_12", sample=True)  # Barnes & Noble, $26 per retained order
    rows = {r["delivery_id"]: r for r in delivery_rows(ctx, scope_id="scope_46")}
    assert rows["delivery_185"]["primary"] == {"name": "net_value", "value": 436.0, "unit": "USD", "status": "confirmed"}


def test_net_value_with_per_ad_terms_from_question():
    blocks = run_tool(make_ctx("case_12", sample=True), "get_delivery_metrics",
                      {"scope_id": "scope_46", "value_per_outcome_usd": [{"ad_id": "ad_51", "value_usd": 30}]})
    rows = {r["delivery_id"]: r for r in payload(blocks)["deliveries"]}
    assert rows["delivery_185"]["primary"]["value"] == 19 * 30 - 58


def test_primary_metric_zero_outcomes_unavailable():
    assert primary_metric("cost_per_outcome", 50.0, 0, "confirmed")["status"] == "unavailable"
    assert primary_metric("max_confirmed_outcomes", 50.0, 0, "confirmed")["value"] == 0


def test_list_scopes_shows_active_limit():
    out = payload(run_tool(CTX, "list_scopes", {}))
    assert {s["scope_id"] for s in out["scopes"]} == {"scope_29", "scope_110"}
    assert any(l["limit_id"] == "ad-limit_01" and l["max_spend_usd"] == 55.0 for l in out["ad_limits"])


def test_ab_test_case01_pools_arms():
    tests = payload(run_tool(CTX, "list_ab_tests", {}))
    ab = next(t for t in tests if t["comparison_id"] == "ab-test_01")
    arms = {a["arm_id"]: a for a in ab["arms"]}
    assert arms["arm_01"]["outcomes"] == 12 and arms["arm_01"]["spend_usd"] == 72.0
    assert arms["arm_02"]["secondary"]["value"] == 4.0


def test_video_segment_timestamp():
    out = payload(run_tool(CTX, "get_video_segments", {"delivery_id": "delivery_03"}))
    seg = next(s for s in out if s["segment_report_id"] == "video-segment_02")
    assert seg["range"] == "00:03–00:04"
    assert seg["cta_clicks"] == 36


def test_view_creative_image_block():
    blocks = run_tool(make_ctx("case_02", sample=True), "view_creative", {"ad_id": "ad_01"})
    assert any(b["type"] == "image" for b in blocks)


def test_view_creative_video_frames():
    blocks = run_tool(CTX, "view_creative", {"ad_id": "ad_13", "timestamps_s": [3]})
    assert [b["type"] for b in blocks].count("image") == 1


def test_view_creative_other_campaign_rejected():
    with pytest.raises(ToolError):
        run_tool(CTX, "view_creative", {"ad_id": "ad_01"})


def test_bad_delivery_rejected():
    with pytest.raises(ToolError):
        run_tool(CTX, "get_video_segments", {"delivery_id": "delivery_999999"})


def test_estimate_test_cost():
    out = payload(run_tool(CTX, "estimate_test_cost", {
        "arm_costs_usd": [40, 40], "one_time_fees_usd": 10, "budget_after_rollout_usd": 15,
        "start_date": "2026-06-06", "delivery_days": 3, "reporting_days": 4, "use_by_date": "2026-06-12"}))
    assert out == {"total_cost_usd": 90, "fits_budget": False, "ready_date": "2026-06-13", "ready_in_time": False}


def test_schemas_cover_tools():
    names = {t["name"] for t in TOOL_SCHEMAS}
    assert names == {"get_request", "get_brief", "list_scopes", "get_delivery_metrics", "list_ab_tests",
                     "get_video_segments", "view_creative", "get_peer_ads", "estimate_test_cost", "submit_plan"}


def test_view_creative_frame_at_video_end():
    ctx = make_ctx("case_16", sample=True)  # Red Bull, campaign_15
    blocks = run_tool(ctx, "view_creative", {"ad_id": "ad_69", "timestamps_s": [5.97, 99]})
    assert [b["type"] for b in blocks].count("image") >= 1


def test_unexpected_tool_failure_becomes_tool_error(monkeypatch):
    import agent.tools as tools

    def boom(ctx):
        raise RuntimeError("disk on fire")

    monkeypatch.setitem(tools.TOOLS, "get_brief", boom)
    with pytest.raises(ToolError, match="disk on fire"):
        run_tool(CTX, "get_brief", {})
