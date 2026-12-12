"""Deterministic checks on a submitted plan. Errors go back to the model; nothing is rewritten here."""

import json
import re
from collections import defaultdict

from agent.data import CaseContext, query
from agent.tools import campaign_ads, case_scopes, delivery_rows
from agent.visibility import active_ad_limit

ID_PATTERN = re.compile(r"\b[a-z]+(?:-[a-z]+)*_\d+\b")
JSON_LISTS = ("allocations", "decision_metrics", "creative_recommendations", "comparisons", "evidence_refs")


def retrieved_ids_from(blocks: list[dict]) -> set[str]:
    """Record IDs (outcome-report_02, scope_29, ...) that appeared in tool result text."""
    return {m for b in blocks if b.get("type") == "text" for m in ID_PATTERN.findall(b["text"])}


def normalize_plan(plan: dict) -> dict:
    """Undo JSON-wrapping slips in long tool inputs so the content is checked, not the wrapping.

    Models sometimes send an array as a JSON string, close it early and keep writing objects, or let the rest of
    the plan ("rationale": ...) spill into that string. Recovered fields never overwrite fields already present.
    """
    fixed = dict(plan)
    for key in JSON_LISTS:
        if isinstance(fixed.get(key), str):
            items, spilled = _decode_objects(fixed[key])
            if items is not None:
                fixed[key] = items
                for k, v in spilled.items():
                    fixed.setdefault(k, v)
    return fixed


def _decode_objects(text: str) -> tuple[list | None, dict]:
    try:
        value = json.loads(text)
        return (value if isinstance(value, list) else None), {}
    except json.JSONDecodeError:
        pass
    decoder, items, i = json.JSONDecoder(), [], 0
    while i < len(text):
        if text[i] in "[],\n\t ":
            i += 1
            continue
        if text[i] == '"':  # the rest of the plan spilled in as "key": value pairs
            try:
                spilled = json.loads("{" + text[i:].rstrip().rstrip("]"))
            except json.JSONDecodeError:
                spilled = {}
            ok = items and all(isinstance(x, dict) for x in items)
            return (items if ok else None), (spilled if isinstance(spilled, dict) else {})
        try:
            value, i = decoder.raw_decode(text, i)
        except json.JSONDecodeError:
            return None, {}
        items += value if isinstance(value, list) else [value]
    return (items if items and all(isinstance(x, dict) for x in items) else None), {}


def _shape_errors(plan: dict) -> list[str]:
    errors = []
    for key in JSON_LISTS:
        value = plan.get(key)
        if value is None:
            errors.append(f"{key} is missing; include it, using [] when there are no entries.")
        elif not isinstance(value, list) or not all(isinstance(x, dict) for x in value):
            got = type(value).__name__ if not isinstance(value, list) else "a list containing non-objects"
            errors.append(f"{key} must be a JSON array of objects, not {got}.")
    for i, m in enumerate(plan.get("decision_metrics") or []):
        for part in ("primary", "secondary"):
            metric = m.get(part) if isinstance(m, dict) else None
            if not isinstance(metric, dict) or not {"name", "value", "unit", "status"} <= metric.keys():
                errors.append(f"decision_metrics[{i}].{part} needs name, value, unit and status.")
    return errors


def check_plan(ctx: CaseContext, plan: dict, retrieved_ids: set[str]) -> list[str]:
    errors = _shape_errors(plan)
    if errors:
        return errors
    req = ctx.request
    budget = float(req["budget_usd"])
    scopes = {s["scope_id"]: s for s in case_scopes(ctx)}
    ads = campaign_ads(ctx, "campaign")

    total = 0.0
    per_scope = defaultdict(float)
    per_pair = defaultdict(float)
    for a in plan["allocations"]:
        ad_id, scope_id, amount = a.get("ad_variant_id"), (a.get("scope") or {}).get("scope_id"), a.get("allocation_usd")
        if not isinstance(amount, int) or isinstance(amount, bool) or amount < 1:
            errors.append(f"Allocation {ad_id}/{scope_id} must be a whole number of USD >= 1, got {amount!r}.")
            amount = float(amount) if isinstance(amount, (int, float)) else 0.0
        total += amount
        if scope_id not in scopes:
            errors.append(f"{scope_id} is not a scope of {ctx.case_id}.")
            continue
        if not scopes[scope_id]["eligible"]:
            errors.append(f"{scope_id} is not eligible for booking.")
        if ad_id not in ads:
            errors.append(f"{ad_id} is not a campaign ad of {ctx.campaign_id}.")
            continue
        per_scope[scope_id] += amount
        per_pair[(ad_id, scope_id)] += amount

    unallocated = plan.get("unallocated_budget_usd")
    if not isinstance(unallocated, (int, float)) or unallocated < 0:
        errors.append(f"unallocated_budget_usd must be a number >= 0, got {unallocated!r}.")
    elif abs(total + unallocated - budget) > 0.01:
        errors.append(f"Budget does not reconcile: allocations {total:g} + unallocated {unallocated:g} != budget {budget:g}.")

    for scope_id, amount in per_scope.items():
        cap = scopes[scope_id]["max_spend_usd"]
        if cap is not None and amount > cap + 0.01:
            errors.append(f"{scope_id} spend cap is {cap:g} USD; plan allocates {amount:g}.")

    for (ad_id, scope_id), amount in per_pair.items():
        limits = query("ad_limits", "select * from ad_limits where scope_id=? and ad_id=?", scope_id, ad_id)
        lim = active_ad_limit(limits, ctx.as_of)
        if lim and lim["max_spend_usd"] is not None and amount > lim["max_spend_usd"] + 0.01:
            errors.append(f"{lim['limit_id']} limits {ad_id} in {scope_id} to {lim['max_spend_usd']:g} USD; "
                          f"plan allocates {amount:g}.")
        secondaries = [d["secondary"] for d in delivery_rows(ctx, scope_id=scope_id, ad_id=ad_id)]
        verdicts = [s["meets_limit"] for s in secondaries if s["meets_limit"] is not None]
        if verdicts and not any(verdicts):
            s = next(s for s in secondaries if s["meets_limit"] is False)
            errors.append(f"{ad_id} in {scope_id} fails the {s['name']} limit ({s['value']}% vs "
                          f"{s['operator']} {s['limit']:g}%, {s.get('report_id')}); do not fund it there.")

    allowed = retrieved_ids | {ctx.case_id, ctx.campaign_id}
    for ref in plan["evidence_refs"]:
        sid = ref.get("source_id")
        if sid not in allowed:
            errors.append(f"evidence_refs cites {sid}, which no tool returned for this case at as_of.")
    return errors
