"""Evaluate an agent run from its traces: one verdict per case, plus the token and cost report.

    uv run --project code python code/evaluation/main.py --run scored-haiku-v4
    uv run --project code python code/evaluation/main.py --run sample-haiku-v4 --sample --no-judge
"""

import argparse
import asyncio
import json
import sys
from collections import Counter
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))

from dotenv import load_dotenv  # noqa: E402

from agent.data import DATASET, load_requests  # noqa: E402
from agent.runner import context, load_trace  # noqa: E402
from evaluation.checks import deterministic_verdict  # noqa: E402
from evaluation.judge import judge_case  # noqa: E402
from evaluation.usage import usage_markdown, usage_summary  # noqa: E402

AREAS = ("evidence", "reasoning", "decision")


def combine(checks: dict, judged: dict | None) -> str:
    """Overall verdict. Automated checks gate; a judge "fail" downgrades a pass to weak.

    A judge "weak" is advisory: in calibration the judge called many official worked plans weak for brevity.
    """
    if checks["decision"]["verdict"] == "fail":
        return "fail"
    if any(checks[a]["verdict"] == "fail" for a in AREAS):
        return "weak"
    if judged and "error" not in judged and any(judged[a]["verdict"] == "fail" for a in AREAS):
        return "weak"
    return "pass"


def case_section(case_id: str, trace: dict | None, checks: dict, judged: dict | None, verdict: str) -> str:
    lines = [f"### {case_id}: {verdict.upper()}", ""]
    if trace is None:
        return "\n".join(lines + ["No trace: the agent did not run for this case.", ""])
    steps = " → ".join(c["name"] for c in trace.get("tool_calls", []))
    lines.append(f"- Agent status: `{trace['status']}`; steps: {steps}")
    for a in AREAS:
        auto = checks[a]["verdict"] + (f" ({'; '.join(checks[a]['notes'][:3])})" if checks[a]["notes"] else "")
        judge = (f"{judged[a]['verdict']}: {judged[a]['reason']}" if judged and a in judged else "not run")
        lines.append(f"- **{a.capitalize()}**: checks {auto}. Judge {judge}")
    allocs = (trace.get("plan") or {}).get("allocations") or []
    lines.append("- Plan: " + (", ".join(f"{x.get('ad_variant_id')}/{(x.get('scope') or {}).get('scope_id')} "
                                         f"${x.get('allocation_usd')}" for x in allocs if isinstance(x, dict))
                               or "nothing funded")
                 + f"; unallocated ${(trace.get('plan') or {}).get('unallocated_budget_usd')}")
    return "\n".join(lines + [""])


async def judge_all(client, items, model: str, effort: str, cache_dir: Path, concurrency: int) -> dict:
    cache_dir.mkdir(parents=True, exist_ok=True)
    sem = asyncio.Semaphore(concurrency)
    out = {}

    async def one(case_id, trace, ctx, checks):
        path = cache_dir / f"{case_id}.json"
        if path.exists():
            out[case_id] = json.loads(path.read_text())
            return
        async with sem:
            out[case_id] = await judge_case(client, trace, ctx, checks, model, effort)
        path.write_text(json.dumps(out[case_id], ensure_ascii=False))

    await asyncio.gather(*(one(*i) for i in items))
    return out


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--run", required=True, help="trace folder under code/traces")
    p.add_argument("--sample", action="store_true", help="the run used the sample requests")
    p.add_argument("--no-judge", action="store_true")
    p.add_argument("--judge-model", default="claude-haiku-5-5")
    p.add_argument("--judge-effort", default="high", help="chosen by evaluation/calibrate.py")
    p.add_argument("--concurrency", type=int, default=8)
    p.add_argument("--out-dir", type=Path, default=CODE / "evaluation")
    args = p.parse_args()

    requests = load_requests(DATASET / ("sample_marketing_requests.csv" if args.sample else "marketing_requests.csv"))
    trace_dir = CODE / "traces" / args.run
    traces = {r["case_id"]: load_trace(trace_dir, r["case_id"]) for r in requests}
    checks = {cid: deterministic_verdict(t, context(r)) if t else None
              for r in requests for cid, t in [(r["case_id"], traces[r["case_id"]])]}

    judged: dict = {}
    if not args.no_judge:
        load_dotenv(CODE.parent / ".env")
        import anthropic

        items = [(r["case_id"], traces[r["case_id"]], context(r), checks[r["case_id"]])
                 for r in requests if traces[r["case_id"]]]
        judged = asyncio.run(judge_all(anthropic.AsyncAnthropic(max_retries=6), items, args.judge_model,
                                       args.judge_effort, trace_dir / "_judge", args.concurrency))

    verdicts = {}
    for r in requests:
        cid = r["case_id"]
        if checks[cid] is None:
            verdicts[cid] = "fail"
        else:
            verdicts[cid] = combine(checks[cid], judged.get(cid))
    counts = Counter(verdicts.values())
    area_fails = {a: sum(1 for c in checks.values() if c and c[a]["verdict"] == "fail") for a in AREAS}
    judge_counts = {a: Counter(j[a]["verdict"] for j in judged.values() if a in j) for a in AREAS}

    md = [
        "# Evaluation",
        "",
        f"Run: `{args.run}` ({len(requests)} requests). Each case is reviewed from evidence retrieval to the "
        "recommendation in two layers:",
        "",
        "1. **Automated checks** (deterministic, from the trace): *Evidence*: brief, scopes and delivery metrics "
        "retrieved, A/B tests looked up when the case has them, a creative inspected when the question is about one, "
        "and every cited source actually returned by a tool at the cutoff. *Reasoning*: every metric in "
        "`decision_metrics` matches the tool-computed value for that ad and scope (and isn't called confirmed when "
        "the record is pending); analyzed comparisons use recorded test and arm IDs; proposed tests state what's held "
        "fixed and a decision rule. *Decision*: the plan checker (budget reconciles, eligible scopes and campaign "
        "ads only, scope caps and ad limits, secondary limit met for funded pairs, citations visible at `as_of`).",
        f"2. **LLM judge** (`{args.judge_model}`, effort {args.judge_effort}): reads the request, retrieved evidence, "
        "check notes and plan, and grades the same three areas pass / weak / fail with a reason. The judge was "
        "calibrated on the 37 official worked plans first (see `judge_calibration.md`): with this model and rubric it "
        "graded 35/37 of them without any fail, so a judge fail is a meaningful signal, while its 'weak' (often about "
        "brevity) is shown as advice only." if not args.no_judge else
        "2. **LLM judge**: not run for this report.",
        "",
        "**Overall verdict**: FAIL if the decision check fails; WEAK if any other automated check fails or the judge "
        "grades any area fail; otherwise PASS.",
        "",
        "## Summary",
        "",
        f"- Overall: {counts.get('pass', 0)} pass, {counts.get('weak', 0)} weak, {counts.get('fail', 0)} fail.",
        f"- Automated check failures: evidence {area_fails['evidence']}, reasoning {area_fails['reasoning']}, "
        f"decision {area_fails['decision']}.",
    ]
    if judged:
        md.append("- Judge grades: " + "; ".join(f"{a} {dict(judge_counts[a])}" for a in AREAS) + ".")
    md += ["", "## Verdicts by case", ""]
    md += [case_section(r["case_id"], traces[r["case_id"]], checks[r["case_id"]] or {}, judged.get(r["case_id"]),
                        verdicts[r["case_id"]]) for r in requests]

    args.out_dir.mkdir(parents=True, exist_ok=True)
    suffix = "_sample" if args.sample else ""
    (args.out_dir / f"evaluation{suffix}.md").write_text("\n".join(md), encoding="utf-8")
    summary = usage_summary([t for t in traces.values() if t], [j for j in judged.values() if "usage" in j])
    (args.out_dir / f"usage_report{suffix}.md").write_text(usage_markdown(summary, args.run), encoding="utf-8")
    print(f"overall {dict(counts)}; check failures {area_fails}; cost ${summary['total']['cost_usd']:.3f}")


if __name__ == "__main__":
    main()
