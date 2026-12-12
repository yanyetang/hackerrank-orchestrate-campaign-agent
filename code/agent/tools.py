"""Evidence tools the agent can call.

Every tool is scoped to one CaseContext: the model can't pick another case or move the
cutoff. Every number carries the ID of the record it came from, so citations come
straight from tool output.
"""

import json
from collections import defaultdict
from datetime import date, timedelta

from agent import media
from agent.data import CaseContext, brief_path, query
from agent.metrics import primary_metric
from agent.visibility import (
    active_ad_limit,
    latest_visible,
    meets_limit,
    outcome_value,
    secondary_value,
    visible,
)


class ToolError(Exception):
    """Bad tool arguments; the loop returns the message to the model as an error result."""


# ---------------------------------------------------------------- record helpers


def _num(value: str | None) -> float | None:
    return float(value) if value not in (None, "") else None


def case_scopes(ctx: CaseContext) -> list[dict]:
    return query("case_scopes", "select * from case_scopes where case_id=? order by scope_id", ctx.case_id)


def _scope_label(s: dict) -> str:
    parts = [s["region"] or s["country"], s["audience"], s["channel"], s["os"], s["language"], s["age_band"]]
    return " · ".join(p for p in parts if p)


def campaign_ads(ctx: CaseContext, source: str | None = None) -> dict[str, dict]:
    sql = "select * from ads where campaign_id=?" + (" and ad_source=?" if source else "")
    params = (ctx.campaign_id, source) if source else (ctx.campaign_id,)
    return {a["ad_id"]: a for a in query("ads", sql, *params)}


def _deliveries(scope_ids: list[str]) -> list[dict]:
    if not scope_ids:
        return []
    marks = ",".join("?" * len(scope_ids))
    return query("delivery_report", f"select * from delivery_report where scope_id in ({marks}) order by delivery_id", *scope_ids)


def _reports(db: str, delivery_id: str) -> list[dict]:
    return query(db, f"select * from {db} where delivery_id=?", delivery_id)


def _latest_by(rows: list[dict], key: str, as_of: str) -> dict[str, dict]:
    groups = defaultdict(list)
    for r in rows:
        groups[r[key]].append(r)
    return {k: r for k, rs in groups.items() if (r := latest_visible(rs, as_of))}


def _secondary(ctx: CaseContext, report: dict | None) -> dict:
    req = ctx.request
    value, status = secondary_value(report, ctx.as_of)
    limit = _num(req["secondary_limit_pct"])
    out = {
        "name": req["secondary_metric"], "value": value, "unit": "percent", "status": status,
        "operator": req["secondary_operator"], "limit": limit,
        "meets_limit": meets_limit(value, req["secondary_operator"], limit),
    }
    if report:
        out.update(report_id=report["report_id"], numerator=report["numerator"],
                   denominator=report["denominator"], window_days=report["window_days"])
        if status == "pending":
            out["settles_on"] = report["settles_on"]
    return out


def _value_terms(ctx: CaseContext, value_terms: dict[str, float] | None, ad_id: str) -> float | None:
    if value_terms and ad_id in value_terms:
        return value_terms[ad_id]
    return _num(ctx.request["outcome_value_usd"])


def delivery_metrics(ctx: CaseContext, d: dict, value_terms: dict[str, float] | None = None) -> dict:
    """One delivery with funnel, outcome, primary and secondary metrics as visible at as_of."""
    req = ctx.request
    outcomes = _reports("outcome_reports", d["delivery_id"])
    latest = _latest_by(outcomes, "event", ctx.as_of)
    funnel = [
        {"event": e, "count": r["count"], "status": outcome_value(r, ctx.as_of)[1], "report_id": r["report_id"]}
        for e, r in sorted(latest.items()) if r["stage"] == "funnel"
    ]
    out_report = latest.get(req["success_event"])
    count, status = outcome_value(out_report, ctx.as_of)
    outcome = {"event": req["success_event"], "count": count, "status": status,
               "report_id": out_report["report_id"] if out_report else None}
    if out_report and out_report["measurement_definition"]:
        outcome["measurement_definition"] = out_report["measurement_definition"]
    if status == "pending":
        outcome["settles_on"] = out_report["settles_on"]

    secondaries = _latest_by(_reports("secondary_reports", d["delivery_id"]), "metric", ctx.as_of)
    row = {
        "delivery_id": d["delivery_id"], "ad_id": d["ad_id"], "scope_id": d["scope_id"],
        "delivery_date": d["delivery_date"], "impressions": d["impressions"], "clicks": d["clicks"],
        "ctr_pct": round(100 * d["clicks"] / d["impressions"], 2) if d["impressions"] else None,
        "interactions": d["interactions"], "video_starts": d["video_starts"], "spend_usd": d["spend_usd"],
        "funnel": funnel, "outcome": outcome,
        "primary": primary_metric(req["objective"], d["spend_usd"], count, status,
                                  _value_terms(ctx, value_terms, d["ad_id"]), _num(req["incentive_cost_usd"])),
        "secondary": _secondary(ctx, secondaries.get(req["secondary_metric"])),
    }
    others = {m: secondary_value(r, ctx.as_of) for m, r in secondaries.items() if m != req["secondary_metric"]}
    if others:
        row["other_secondary"] = {m: {"value": v, "status": s} for m, (v, s) in others.items()}
    return row


def delivery_rows(ctx: CaseContext, scope_id: str | None = None, ad_id: str | None = None,
                  value_terms: dict[str, float] | None = None) -> list[dict]:
    scope_ids = [s["scope_id"] for s in case_scopes(ctx)]
    if scope_id:
        if scope_id not in scope_ids:
            raise ToolError(f"{scope_id} is not a scope of {ctx.case_id}. Call list_scopes.")
        scope_ids = [scope_id]
    rows = [d for d in _deliveries(scope_ids) if d["delivery_date"] <= ctx.as_of]
    if ad_id:
        rows = [d for d in rows if d["ad_id"] == ad_id]
    return [delivery_metrics(ctx, d, value_terms) for d in rows]


def _case_delivery_ids(ctx: CaseContext) -> set[str]:
    return {d["delivery_id"] for d in _deliveries([s["scope_id"] for s in case_scopes(ctx)])}


def _check_delivery(ctx: CaseContext, delivery_id: str) -> None:
    if delivery_id not in _case_delivery_ids(ctx):
        raise ToolError(f"{delivery_id} is not a delivery of {ctx.case_id}. Call get_delivery_metrics.")


def _mmss(ms: int) -> str:
    s = ms // 1000
    return f"{s // 60:02d}:{s % 60:02d}"


# ---------------------------------------------------------------- tools


def get_request(ctx: CaseContext) -> dict:
    return ctx.request


def get_brief(ctx: CaseContext) -> dict:
    return {"campaign_id": ctx.campaign_id, "brief": brief_path(ctx.campaign_id).read_text(encoding="utf-8")}


def list_scopes(ctx: CaseContext) -> dict:
    scopes = case_scopes(ctx)
    ads = campaign_ads(ctx, "campaign")
    limits, upcoming = [], []
    for s in scopes:
        rows = query("ad_limits", "select * from ad_limits where scope_id=?", s["scope_id"])
        by_ad = defaultdict(list)
        for r in rows:
            by_ad[r["ad_id"]].append(r)
        for ad_id, rs in sorted(by_ad.items()):
            if lim := active_ad_limit(rs, ctx.as_of):
                limits.append({k: lim[k] for k in ("limit_id", "scope_id", "ad_id", "max_spend_usd",
                                                   "remaining_capacity", "effective_on", "reason")})
            for r in visible(rs, ctx.as_of):
                if r["effective_on"] > ctx.as_of:
                    upcoming.append({k: r[k] for k in ("limit_id", "scope_id", "ad_id", "max_spend_usd",
                                                       "remaining_capacity", "effective_on", "reason")})
    return {
        "scopes": [{"scope_id": s["scope_id"], "market": _scope_label(s), "platform": s["platform"],
                    "device": s["device"], "eligible": bool(s["eligible"]), "max_spend_usd": s["max_spend_usd"]}
                   for s in scopes],
        "campaign_ads": sorted(ads),
        "ad_limits": limits,
        "announced_not_yet_effective": upcoming,
    }


def get_delivery_metrics(ctx: CaseContext, scope_id: str | None = None, ad_id: str | None = None,
                         value_per_outcome_usd: list[dict] | None = None) -> dict:
    terms = {t["ad_id"]: float(t["value_usd"]) for t in value_per_outcome_usd or []}
    return {"objective": ctx.request["objective"], "deliveries": delivery_rows(ctx, scope_id, ad_id, terms)}


def list_ab_tests(ctx: CaseContext) -> list[dict]:
    case_ids = _case_delivery_ids(ctx)
    rows = query("ab_tests", "select * from ab_tests order by comparison_id, arm_id, delivery_id")
    touching = {r["comparison_id"] for r in rows if r["delivery_id"] in case_ids and r["reported_on"] <= ctx.as_of}
    out = []
    for cid in sorted(touching):
        arms = defaultdict(list)
        for r in rows:
            if r["comparison_id"] == cid:
                arms[r["arm_id"]].append(r)
        arm_out = []
        for arm_id, members in sorted(arms.items()):
            dels = []
            for m in members:
                d = query("delivery_report", "select * from delivery_report where delivery_id=?", m["delivery_id"])[0]
                dels.append(delivery_metrics(ctx, d))
            spend = sum(d["spend_usd"] for d in dels)
            counts = [d["outcome"]["count"] for d in dels]
            settled = all(c is not None for c in counts)
            outcomes = sum(counts) if settled else None
            sec = [d["secondary"] for d in dels]
            if all(s["status"] == "confirmed" for s in sec):
                num = sum(s["numerator"] for s in sec)
                den = sum(s["denominator"] for s in sec)
                pooled = {"report_id": None, "numerator": num, "denominator": den, "settles_on": None,
                          "window_days": sec[0]["window_days"], "reported_on": ctx.as_of}
                secondary = _secondary(ctx, pooled)
                secondary.pop("report_id")
            else:
                secondary = {"status": "pending" if any(s["status"] == "pending" for s in sec) else "unavailable",
                             "value": None, "meets_limit": None}
            arm_out.append({
                "arm_id": arm_id,
                "delivery_ids": [d["delivery_id"] for d in dels],
                "ad_ids": sorted({d["ad_id"] for d in dels}),
                "scope_ids": sorted({d["scope_id"] for d in dels}),
                "assignment_method": members[0]["assignment_method"],
                "changed_element": members[0]["changed_element"],
                "spend_usd": spend,
                "outcomes": outcomes,
                "outcome_status": "confirmed" if settled else "pending_or_unavailable",
                "primary": primary_metric(ctx.request["objective"], spend, outcomes,
                                          "confirmed" if settled else "pending",
                                          _num(ctx.request["outcome_value_usd"]), _num(ctx.request["incentive_cost_usd"])),
                "secondary": secondary,
                "outcome_report_ids": [d["outcome"]["report_id"] for d in dels],
                "secondary_report_ids": [d["secondary"].get("report_id") for d in dels],
            })
        out.append({"comparison_id": cid, "held_fixed": arms[next(iter(arms))][0]["held_fixed"],
                    "reported_on": max(r["reported_on"] for rs in arms.values() for r in rs), "arms": arm_out})
    return out


def get_video_segments(ctx: CaseContext, delivery_id: str) -> list[dict]:
    _check_delivery(ctx, delivery_id)
    rows = visible(query("video_segment_metrics", "select * from video_segment_metrics where delivery_id=? "
                                                  "order by segment_start_ms", delivery_id), ctx.as_of)
    return [{
        "segment_report_id": r["segment_report_id"],
        "range": f"{_mmss(r['segment_start_ms'])}–{_mmss(r['segment_end_ms'])}",
        "start_ms": r["segment_start_ms"], "end_ms": r["segment_end_ms"],
        "playbacks_at_start": r["playbacks_at_start"], "playbacks_at_end": r["playbacks_at_end"],
        "retention_pct": round(100 * r["playbacks_at_end"] / r["playbacks_at_start"], 1) if r["playbacks_at_start"] else None,
        "cta_clicks": r["cta_clicks"],
    } for r in rows]


def view_creative(ctx: CaseContext, ad_id: str, timestamps_s: list[float] | None = None) -> list[dict]:
    ad = campaign_ads(ctx).get(ad_id)
    if not ad:
        raise ToolError(f"{ad_id} is not an ad (campaign or peer) of {ctx.campaign_id}.")
    paths = media.media_paths(ad["media_path"])
    info = {k: ad[k] for k in ("ad_id", "brand", "ad_source", "ad_copy", "cta")}
    images = []
    if not paths:
        info["media"] = "none (text-only ad)"
    elif paths[0].suffix.lower() == ".mp4":
        duration = media.video_duration_s(paths[0])
        stamps = timestamps_s or [0, min(3, duration / 2), duration / 2]
        stamps = sorted({round(min(max(t, 0), max(duration - 0.25, 0)), 2) for t in stamps})[:6]
        info.update(media="video", duration_s=round(duration, 2), frames_at_s=stamps)
        images = [media.frame(paths[0], t) for t in stamps]
    else:
        info.update(media="image" if len(paths) == 1 else f"carousel of {len(paths)} images",
                    files=[p.name for p in paths])
        images = [media.still(p) for p in paths[:4]]
    return [{"type": "text", "text": json.dumps(info, ensure_ascii=False)}, *images]


def get_peer_ads(ctx: CaseContext) -> list[dict]:
    out = []
    for ad_id, ad in sorted(campaign_ads(ctx, "peer").items()):
        dels = []
        for d in query("delivery_report", "select * from delivery_report where ad_id=? order by delivery_id", ad_id):
            if d["delivery_date"] > ctx.as_of:
                continue
            scope = query("case_scopes", "select * from case_scopes where scope_id=?", d["scope_id"])
            latest = _latest_by(_reports("outcome_reports", d["delivery_id"]), "event", ctx.as_of)
            dels.append({
                "delivery_id": d["delivery_id"], "market": _scope_label(scope[0]) if scope else None,
                "delivery_date": d["delivery_date"], "impressions": d["impressions"], "clicks": d["clicks"],
                "spend_usd": d["spend_usd"],
                "events": [{"event": e, "stage": r["stage"], "count": r["count"], "report_id": r["report_id"],
                            "measurement_definition": r["measurement_definition"]} for e, r in sorted(latest.items())],
            })
        out.append({"ad_id": ad_id, "brand": ad["brand"], "ad_copy": ad["ad_copy"], "cta": ad["cta"],
                    "media_path": ad["media_path"], "deliveries": dels})
    return out


def estimate_test_cost(ctx: CaseContext, arm_costs_usd: list[float], budget_after_rollout_usd: float,
                       one_time_fees_usd: float = 0, start_date: str | None = None, delivery_days: int | None = None,
                       reporting_days: int | None = None, use_by_date: str | None = None) -> dict:
    total = sum(arm_costs_usd) + (one_time_fees_usd or 0)
    out = {"total_cost_usd": total, "fits_budget": total <= budget_after_rollout_usd}
    if start_date and delivery_days is not None:
        ready = date.fromisoformat(start_date) + timedelta(days=delivery_days + (reporting_days or 0))
        out["ready_date"] = ready.isoformat()
        if use_by_date:
            out["ready_in_time"] = ready.isoformat() <= use_by_date
    return out


TOOLS = {f.__name__: f for f in (get_request, get_brief, list_scopes, get_delivery_metrics, list_ab_tests,
                                 get_video_segments, view_creative, get_peer_ads, estimate_test_cost)}


def run_tool(ctx: CaseContext, name: str, args: dict) -> list[dict]:
    """Run one tool and return tool_result content blocks."""
    if name not in TOOLS:
        raise ToolError(f"Unknown tool {name}.")
    try:
        result = TOOLS[name](ctx, **args)
    except ToolError:
        raise
    except TypeError as e:
        raise ToolError(f"Bad arguments for {name}: {e}") from e
    except Exception as e:  # a tool bug or media failure must not end the case
        raise ToolError(f"{name} failed: {e}") from e
    if name == "view_creative":
        return result
    return [{"type": "text", "text": json.dumps(result, ensure_ascii=False, separators=(",", ":"))}]


# ---------------------------------------------------------------- schemas

_STR = {"type": "string"}
_NUM = {"type": "number"}


def _obj(props: dict, required: list[str] | None = None) -> dict:
    return {"type": "object", "properties": props, "required": required or [], "additionalProperties": False}


_SCOPE = _obj({"scope_id": _STR}, ["scope_id"])
_METRIC = {"type": "object", "properties": {"name": _STR, "value": {"type": ["number", "null"]}, "unit": _STR,
                                            "status": {"enum": ["confirmed", "pending", "unavailable",
                                                                "partial_window", "projected"]}},
           "required": ["name", "value", "unit", "status"]}

TOOL_SCHEMAS = [
    {"name": "get_request", "description": "The client request: budget, objective, success event, value terms, "
     "secondary metric with operator and limit, as_of cutoff, decision deadline, and the question.",
     "input_schema": _obj({})},
    {"name": "get_brief", "description": "The campaign brief: goal, audience, qualifying outcome, budget, deadline.",
     "input_schema": _obj({})},
    {"name": "list_scopes", "description": "This case's placements (scopes) with eligibility and spend caps, the "
     "campaign's ad IDs, ad-specific spend limits in effect at as_of, and limits announced but not yet effective.",
     "input_schema": _obj({})},
    {"name": "get_delivery_metrics", "description": "Delivery-level results visible at as_of for this case: spend, "
     "impressions, clicks, funnel counts, qualifying outcomes, the primary metric for the request objective, and the "
     "secondary metric with its limit check. Every value has its report ID. Filter by scope and/or ad. For net_value "
     "questions that state per-ad value terms, pass them as value_per_outcome_usd.",
     "input_schema": _obj({"scope_id": _STR, "ad_id": _STR,
                           "value_per_outcome_usd": {"type": "array", "items": _obj(
                               {"ad_id": _STR, "value_usd": _NUM}, ["ad_id", "value_usd"])}})},
    {"name": "list_ab_tests", "description": "Completed A/B comparisons that include this case's deliveries and were "
     "reported by as_of: what changed, what was held fixed, assignment, and pooled spend, outcomes, primary and "
     "secondary results per arm.", "input_schema": _obj({})},
    {"name": "get_video_segments", "description": "Playback retention and CTA clicks by timestamp range for one video "
     "delivery. Timestamps are from the start of the original video.",
     "input_schema": _obj({"delivery_id": _STR}, ["delivery_id"])},
    {"name": "view_creative", "description": "Look at an ad: copy, CTA, and the image(s) or video frames. For videos, "
     "pass timestamps_s to see specific moments (default: start, ~3s, middle).",
     "input_schema": _obj({"ad_id": _STR, "timestamps_s": {"type": "array", "items": _NUM}}, ["ad_id"])},
    {"name": "get_peer_ads", "description": "Peer (competitor) ads for this campaign with their deliveries, outcome "
     "events and measurement definitions. Use only as a benchmark when goal, audience and window are comparable.",
     "input_schema": _obj({})},
    {"name": "estimate_test_cost", "description": "Cost and timing of a proposed A/B test: sums arm costs and one-time "
     "fees, compares to the budget left after the rollout, and dates when results are ready.",
     "input_schema": _obj({"arm_costs_usd": {"type": "array", "items": _NUM}, "budget_after_rollout_usd": _NUM,
                           "one_time_fees_usd": _NUM, "start_date": _STR, "delivery_days": {"type": "integer"},
                           "reporting_days": {"type": "integer"}, "use_by_date": _STR},
                          ["arm_costs_usd", "budget_after_rollout_usd"])},
    {"name": "submit_plan", "description": "Submit the final campaign plan. It is checked against budget, eligibility, "
     "caps, ad limits, the secondary limit and citations; fix any errors returned and submit again.",
     "input_schema": _obj({
         "allocations": {"type": "array", "items": _obj(
             {"ad_variant_id": _STR, "scope": _SCOPE, "allocation_usd": {"type": "integer"}},
             ["ad_variant_id", "scope", "allocation_usd"])},
         "unallocated_budget_usd": _NUM,
         "decision_metrics": {"type": "array", "items": {"type": "object", "properties": {
             "ad_variant_id": _STR, "scope": _SCOPE, "primary": _METRIC,
             "secondary": {"type": "object", "properties": {**_METRIC["properties"], "operator": _STR, "limit": _NUM,
                                                            "meets_limit": {"type": ["boolean", "null"]}},
                           "required": ["name", "value", "unit", "status", "operator", "limit", "meets_limit"]}},
             "required": ["ad_variant_id", "scope", "primary", "secondary"]}},
         "creative_recommendations": {"type": "array", "items": {"type": "object", "properties": {
             "ad_variant_id": {"type": ["string", "null"]}, "element": _STR, "reference": _STR,
             "proposed_change": _STR, "reason": _STR, "source_id": _STR},
             "required": ["ad_variant_id", "element", "proposed_change"]}},
         "comparisons": {"type": "array", "items": {"type": "object", "properties": {
             "status": {"enum": ["analyzed", "proposed"]}, "comparison_id": {"type": ["string", "null"]},
             "arms": {"type": "array", "items": _STR}, "varied": {"type": "array", "items": _STR},
             "held_fixed": {"type": "array", "items": _STR}, "finding": _STR, "decision_rule": _STR},
             "required": ["status", "comparison_id", "arms", "varied", "held_fixed"]}},
         "evidence_refs": {"type": "array", "items": _obj({"source_id": _STR, "detail": _STR}, ["source_id", "detail"])},
         "rationale": _STR,
     }, ["allocations", "unallocated_budget_usd", "decision_metrics", "creative_recommendations", "comparisons",
         "evidence_refs", "rationale"])},
]
