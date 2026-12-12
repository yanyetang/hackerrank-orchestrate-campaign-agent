"""Calibrate the LLM judge on the official worked plans before trusting it.

A judge that grades HackerRank's own sample answers as weak or fail is measuring itself, not the agent.
Each candidate judge grades the 37 worked plans in dataset/sample_output.csv, given the same evidence the agent's
tools return for those cases.

    uv run --project code python code/evaluation/calibrate.py
"""

import asyncio
import csv
import json
import sys
from collections import Counter
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))

from dotenv import load_dotenv  # noqa: E402

from agent.data import DATASET, load_requests  # noqa: E402
from agent.pricing import cost_usd  # noqa: E402
from agent.runner import context  # noqa: E402
from agent.tools import ToolError, run_tool  # noqa: E402
from evaluation.checks import deterministic_verdict  # noqa: E402
from evaluation.judge import judge_case  # noqa: E402

CANDIDATES = [("claude-haiku-5-5", "high"), ("claude-sonnet-5-5", "low")]
AREAS = ("evidence", "reasoning", "decision")


def gold_trace(ctx, row: dict) -> dict:
    """A trace as if an agent had called every evidence tool and submitted the worked plan."""
    calls = [("get_brief", {}), ("list_scopes", {}), ("get_delivery_metrics", {}), ("list_ab_tests", {}),
             ("get_peer_ads", {})]
    deliveries = json.loads(run_tool(ctx, "get_delivery_metrics", {})[0]["text"])["deliveries"]
    calls += [("get_video_segments", {"delivery_id": d["delivery_id"]}) for d in deliveries if d["video_starts"]]
    results = []
    for i, (name, args) in enumerate(calls):
        try:
            results.append({"type": "tool_result", "tool_use_id": f"t{i}", "content": run_tool(ctx, name, args)})
        except ToolError:
            pass
    plan = {k.removesuffix("_json"): json.loads(v) if k.endswith("_json") else v for k, v in row.items() if k != "case_id"}
    plan["unallocated_budget_usd"] = float(plan["unallocated_budget_usd"])
    return {"case_id": ctx.case_id, "status": "ok", "plan": plan,
            "tool_calls": [{"name": n, "input": a} for n, a in calls] + [{"name": "submit_plan", "input": "..."}],
            "messages": [{"role": "user", "content": results}]}


async def main() -> None:
    load_dotenv(CODE.parent / ".env")
    import anthropic

    client = anthropic.AsyncAnthropic(max_retries=6)
    requests = {r["case_id"]: r for r in load_requests(DATASET / "sample_marketing_requests.csv")}
    gold = list(csv.DictReader(open(DATASET / "sample_output.csv", encoding="utf-8")))
    items = []
    for row in gold:
        ctx = context(requests[row["case_id"]])
        trace = gold_trace(ctx, row)
        items.append((ctx, trace, deterministic_verdict(trace, ctx)))
    auto_fail = Counter(a for _, _, v in items for a in AREAS if v[a]["verdict"] == "fail")

    sem = asyncio.Semaphore(8)
    lines = ["# Judge calibration on the official worked plans", "",
             f"{len(items)} worked plans from `dataset/sample_output.csv`, graded with the evidence our tools return "
             "for each case. A trustworthy judge should pass almost all of them.", "",
             f"Automated checks on the same plans: {len(items) - sum(1 for _, _, v in items if v['overall'] != 'pass')}"
             f"/{len(items)} pass all three areas (failures by area: {dict(auto_fail) or 'none'}).", "",
             "| Judge | Effort | Evidence pass | Reasoning pass | Decision pass | All three pass | No area fails | Cost (USD) |",
             "|---|---|---|---|---|---|---|---|"]
    for model, effort in CANDIDATES:
        async def one(ctx, trace, checks):
            async with sem:
                return await judge_case(client, trace, ctx, checks, model, effort)
        results = await asyncio.gather(*(one(*i) for i in items))
        ok = [r for r in results if "error" not in r]
        passes = {a: sum(r[a]["verdict"] == "pass" for r in ok) for a in AREAS}
        all_pass = sum(all(r[a]["verdict"] == "pass" for a in AREAS) for r in ok)
        no_fail = sum(all(r[a]["verdict"] != "fail" for a in AREAS) for r in ok)
        cost = sum(cost_usd(model, r["usage"]) for r in results)
        n = len(ok)
        lines.append(f"| `{model}` | {effort} | {passes['evidence']}/{n} | {passes['reasoning']}/{n} | "
                     f"{passes['decision']}/{n} | {all_pass}/{n} | {no_fail}/{n} | {cost:.3f} |")
        print(lines[-1], flush=True)
        (CODE / "evaluation" / "calibration").mkdir(exist_ok=True)
        (CODE / "evaluation" / "calibration" / f"{model}-{effort}.json").write_text(
            json.dumps({ctx.case_id: r for (ctx, _, _), r in zip(items, results)}, ensure_ascii=False, indent=1))
    (CODE / "evaluation" / "judge_calibration.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    asyncio.run(main())
