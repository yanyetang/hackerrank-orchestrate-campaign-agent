"""Turn plans into output.csv rows with the exact header, compact JSON and LF line endings."""

import csv
import json
from pathlib import Path

HEADER = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
          "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]
JSON_FIELDS = ["allocations", "decision_metrics", "creative_recommendations", "comparisons", "evidence_refs"]
NO_PLAN = "No plan was produced for this request, so the full budget is left unallocated."


def _compact(value) -> str:
    return json.dumps(value if isinstance(value, list) else [], ensure_ascii=False, separators=(",", ":"))


def _number(value: float):
    value = float(value)
    return int(value) if value.is_integer() else round(value, 2)


def plan_to_row(case_id: str, plan: dict | None, budget: float) -> dict:
    """budget is the request's budget_usd, used for the fallback row when there is no plan."""
    if plan is None:
        row = {f"{k}_json": "[]" for k in JSON_FIELDS}
        return {"case_id": case_id, **row, "unallocated_budget_usd": _number(budget), "rationale": NO_PLAN}
    row = {f"{k}_json": _compact(plan.get(k)) for k in JSON_FIELDS}
    return {"case_id": case_id, **row, "unallocated_budget_usd": _number(plan.get("unallocated_budget_usd", budget)),
            "rationale": " ".join(str(plan.get("rationale", "")).split())}


def write_csv(rows: list[dict], path: Path, expected_ids: list[str]) -> None:
    by_id = {r["case_id"]: r for r in rows}
    missing = [c for c in expected_ids if c not in by_id]
    extra = [c for c in by_id if c not in set(expected_ids)]
    if missing or extra or len(rows) != len(by_id):
        raise ValueError(f"CSV rows don't match requests: missing={missing[:5]} extra={extra[:5]}")
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        for case_id in expected_ids:
            writer.writerow(by_id[case_id])
