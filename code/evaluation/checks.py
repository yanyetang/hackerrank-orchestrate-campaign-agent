"""Deterministic review of one agent trace: evidence retrieved, reasoning consistent with the records, decision valid."""

import json
import re

from agent.checker import check_plan, retrieved_ids_from
from agent.data import CaseContext
from agent.tools import ToolError, delivery_rows, run_tool

REQUIRED_TOOLS = ("get_brief", "list_scopes", "get_delivery_metrics")
# Words that clearly ask about what viewers saw; "creative" alone is too generic ("the Chicago creative").
CREATIVE_WORDS = re.compile(r"timestamp|\bvideo|\bopening\b|\bscene\b|\bframe\b|\bheadline|\bimage\b|\bphoto|"
                            r"line of copy|\bcaption|\bthumbnail|\bvisual", re.I)


def trace_retrieved_ids(trace: dict) -> set[str]:
    ids: set[str] = set()
    for m in trace.get("messages", []):
        if isinstance(m["content"], list):
            for b in m["content"]:
                if b.get("type") == "tool_result" and isinstance(b.get("content"), list):
                    ids |= retrieved_ids_from(b["content"])
    return ids


def _verdict(notes: list[str]) -> dict:
    return {"verdict": "fail" if notes else "pass", "notes": notes}


def _close(a, b) -> bool:
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= 0.011


def evidence_check(trace: dict, ctx: CaseContext) -> dict:
    called = {c["name"] for c in trace.get("tool_calls", [])}
    notes = [f"never called {t}" for t in REQUIRED_TOOLS if t not in called]
    if "list_ab_tests" not in called and json.loads(run_tool(ctx, "list_ab_tests", {})[0]["text"]):
        notes.append("the case has completed A/B tests but list_ab_tests was never called")
    if CREATIVE_WORDS.search(ctx.request["question"]) and not called & {"view_creative", "get_video_segments"}:
        notes.append("question is about the creative but no creative or video segment was inspected")
    plan = trace.get("plan") or {}
    retrieved = trace_retrieved_ids(trace) | {ctx.case_id, ctx.campaign_id}
    refs = plan.get("evidence_refs") if isinstance(plan.get("evidence_refs"), list) else []
    unretrieved = sorted({str(r.get("source_id")) for r in refs if isinstance(r, dict)} - retrieved)
    if unretrieved:
        notes.append(f"cites sources no tool returned: {', '.join(map(str, unretrieved[:5]))}")
    if plan and not refs:
        notes.append("no evidence_refs")
    return _verdict(notes)


def reasoning_check(trace: dict, ctx: CaseContext) -> dict:
    plan = trace.get("plan")
    if not plan:
        return _verdict(["no plan to review"])
    notes = []
    for m in plan.get("decision_metrics") or []:
        if not isinstance(m, dict):
            continue
        ad_id, scope_id = m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id")
        try:
            rows = delivery_rows(ctx, scope_id=scope_id, ad_id=ad_id)
        except ToolError:
            notes.append(f"decision_metrics names {scope_id}, which is not a scope of this case")
            continue
        if not rows:
            continue
        for part in ("primary", "secondary"):
            claimed = (m.get(part) or {}).get("value")
            if not any(_close(claimed, r[part]["value"]) for r in rows):
                actual = [r[part]["value"] for r in rows]
                notes.append(f"{ad_id}/{scope_id} {part} {claimed} does not match the records {actual}")
            elif (m.get(part) or {}).get("status") == "confirmed" and all(r[part]["status"] != "confirmed" for r in rows):
                notes.append(f"{ad_id}/{scope_id} {part} is reported confirmed but the records are not settled")
    tests = {t["comparison_id"]: {a["arm_id"] for a in t["arms"]}
             for t in json.loads(run_tool(ctx, "list_ab_tests", {})[0]["text"])}
    for c in plan.get("comparisons") or []:
        if not isinstance(c, dict):
            continue
        if c.get("status") == "analyzed":
            cid = c.get("comparison_id")
            if cid not in tests:
                notes.append(f"analyzed comparison {cid} is not a completed test visible for this case")
            elif not set(c.get("arms") or []) <= tests[cid]:
                notes.append(f"{cid} arms {c.get('arms')} don't match the recorded arms {sorted(tests[cid])}")
            if not c.get("finding"):
                notes.append(f"{cid} has no finding")
        elif c.get("status") == "proposed":
            if not c.get("decision_rule"):
                notes.append("proposed test has no decision_rule")
            if not c.get("held_fixed"):
                notes.append("proposed test does not say what is held fixed")
    return _verdict(notes)


def decision_check(trace: dict, ctx: CaseContext) -> dict:
    plan = trace.get("plan")
    if not plan:
        return _verdict([f"no plan submitted (status {trace.get('status')})"])
    errors = check_plan(ctx, plan, trace_retrieved_ids(trace))
    return _verdict(errors)


def deterministic_verdict(trace: dict, ctx: CaseContext) -> dict:
    v = {"evidence": evidence_check(trace, ctx), "reasoning": reasoning_check(trace, ctx),
         "decision": decision_check(trace, ctx)}
    parts = [v[k]["verdict"] for k in ("evidence", "reasoning", "decision")]
    v["overall"] = "pass" if all(p == "pass" for p in parts) else "fail" if v["decision"]["verdict"] == "fail" else "partial"
    return v
