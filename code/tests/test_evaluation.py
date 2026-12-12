import csv
import json

from conftest import make_ctx

from agent.data import DATASET
from agent.tools import run_tool
from evaluation.checks import deterministic_verdict, trace_retrieved_ids
from evaluation.usage import usage_summary

CTX = make_ctx("case_01", sample=True)
GOLD = next(r for r in csv.DictReader(open(DATASET / "sample_output.csv", encoding="utf-8")) if r["case_id"] == "case_01")
PLAN = {k.removesuffix("_json"): json.loads(v) if k.endswith("_json") else v for k, v in GOLD.items() if k != "case_id"}
PLAN["unallocated_budget_usd"] = float(PLAN["unallocated_budget_usd"])
CALLS = [("get_brief", {}), ("list_scopes", {}), ("get_delivery_metrics", {}), ("list_ab_tests", {}),
         ("get_video_segments", {"delivery_id": "delivery_03"})]


def trace(plan=PLAN, calls=CALLS, status="ok"):
    results = [{"type": "tool_result", "tool_use_id": f"t{i}", "content": run_tool(CTX, n, a)}
               for i, (n, a) in enumerate(calls)]
    return {"case_id": "case_01", "status": status, "plan": plan, "checker_errors": [],
            "tool_calls": [{"name": n, "input": a} for n, a in calls] + [{"name": "submit_plan", "input": "..."}],
            "messages": [{"role": "user", "content": "q"}, {"role": "user", "content": results}],
            "usage": {"calls": 2, "input_tokens": 100, "output_tokens": 50, "cache_read_input_tokens": 1000,
                      "cache_creation_input_tokens": 200}, "model": "claude-haiku-5-5"}


def test_worked_answer_trace_passes_all_three():
    v = deterministic_verdict(trace(), CTX)
    assert (v["evidence"]["verdict"], v["reasoning"]["verdict"], v["decision"]["verdict"]) == ("pass", "pass", "pass")


def test_missing_brief_and_ab_lookup_fails_evidence():
    v = deterministic_verdict(trace(calls=[("list_scopes", {}), ("get_delivery_metrics", {})]), CTX)
    assert v["evidence"]["verdict"] == "fail"
    notes = " ".join(v["evidence"]["notes"])
    assert "get_brief" in notes and "list_ab_tests" in notes


def test_wrong_metric_value_fails_reasoning():
    plan = json.loads(json.dumps(PLAN))
    plan["decision_metrics"][0]["primary"]["value"] = 4.5
    v = deterministic_verdict(trace(plan=plan), CTX)
    assert v["reasoning"]["verdict"] == "fail"


def test_checker_failure_fails_decision():
    plan = {**PLAN, "unallocated_budget_usd": 0}
    v = deterministic_verdict(trace(plan=plan, status="checker_failed"), CTX)
    assert v["decision"]["verdict"] == "fail"


def test_no_plan_fails_everything_but_reports():
    v = deterministic_verdict(trace(plan=None, status="no_submit"), CTX)
    assert v["decision"]["verdict"] == "fail"


def test_trace_retrieved_ids():
    assert {"outcome-report_02", "ab-test_01", "video-segment_02"} <= trace_retrieved_ids(trace())


def test_usage_summary_sums_and_prices():
    s = usage_summary([trace(), trace()], judge=[])
    m = s["models"]["claude-haiku-5-5"]
    assert m["calls"] == 4 and m["input_tokens"] == 200 and m["output_tokens"] == 100
    expected = (200 * 0.10 + 400 * 0.10 * 1.25 + 2000 * 0.10 * 0.1 + 100 * 0.50) / 1e6
    assert abs(m["cost_usd"] - expected) < 1e-9
    assert s["requests"] == 2


def test_combine_judge_weak_is_advisory_but_fail_downgrades():
    from evaluation.main import combine

    ok = {a: {"verdict": "pass", "notes": []} for a in ("evidence", "reasoning", "decision")}
    weak = {a: {"verdict": "weak", "reason": "r"} for a in ("evidence", "reasoning", "decision")}
    failed = {**weak, "decision": {"verdict": "fail", "reason": "r"}}
    assert combine(ok, weak) == "pass"
    assert combine(ok, failed) == "weak"
    assert combine({**ok, "decision": {"verdict": "fail", "notes": ["x"]}}, None) == "fail"


def _metric(ad, scope, primary, secondary, pstatus="confirmed"):
    return {"ad_variant_id": ad, "scope": {"scope_id": scope},
            "primary": {"name": "x", "value": primary, "unit": "USD", "status": pstatus},
            "secondary": {"name": "y", "value": secondary, "unit": "percent", "status": "confirmed"}}


def test_pooled_value_across_deliveries_is_accepted():
    from evaluation.checks import reasoning_check
    from agent.tools import delivery_rows

    ctx = make_ctx("case_12", sample=True)
    rows = [r for r in delivery_rows(ctx) if len([x for x in delivery_rows(ctx) if x["ad_id"] == r["ad_id"]
                                                  and x["scope_id"] == r["scope_id"]]) > 1]
    if not rows:  # this case has one delivery per pair; pooled == single, so just ensure no false flag
        rows = delivery_rows(ctx)[:1]
    r = rows[0]
    plan = {**PLAN, "comparisons": [], "decision_metrics": [_metric(r["ad_id"], r["scope_id"], r["primary"]["value"],
                                                                    r["secondary"]["value"])]}
    assert reasoning_check({"plan": plan}, ctx)["verdict"] == "pass"


def test_pooled_rate_recomputed_from_counts():
    from evaluation.checks import pooled_values

    rows = [{"spend_usd": 50.0, "outcome": {"count": 10, "status": "confirmed"},
             "secondary": {"numerator": 1, "denominator": 20, "status": "confirmed"}},
            {"spend_usd": 30.0, "outcome": {"count": 6, "status": "confirmed"},
             "secondary": {"numerator": 2, "denominator": 10, "status": "confirmed"}}]
    pooled = pooled_values(rows, "cost_per_outcome", None, None)
    assert pooled["primary"] == 5.0 and pooled["secondary"] == 10.0


def test_net_value_uses_terms_the_agent_passed():
    from evaluation.checks import value_terms_from_trace

    t = {"tool_calls": [{"name": "get_delivery_metrics",
                         "input": {"value_per_outcome_usd": [{"ad_id": "ad_09", "value_usd": 22}]}}]}
    assert value_terms_from_trace(t) == {"ad_09": 22.0}


def test_projected_metric_not_compared_to_history():
    from evaluation.checks import reasoning_check

    plan = {**PLAN, "comparisons": [], "decision_metrics": [_metric("ad_12", "scope_110", 11, 4.0, "projected")]}
    assert reasoning_check({"plan": plan}, CTX)["verdict"] == "pass"
