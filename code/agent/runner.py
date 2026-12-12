"""Run many cases concurrently, save one trace per case, and rebuild the CSV from traces."""

import asyncio
import json
import time
from pathlib import Path

from agent.csv_out import plan_to_row, write_csv
from agent.data import CaseContext
from agent.loop import run_case
from agent.pricing import cost_usd

FINISHED = {"ok", "checker_failed"}


def context(row: dict) -> CaseContext:
    return CaseContext(case_id=row["case_id"], campaign_id=row["campaign_id"], as_of=row["as_of"], request=row)


def load_trace(trace_dir: Path, case_id: str) -> dict | None:
    path = trace_dir / f"{case_id}.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


async def run_all(client, requests: list[dict], trace_dir: Path, model: str, effort: str, concurrency: int) -> None:
    trace_dir.mkdir(parents=True, exist_ok=True)
    todo = [r for r in requests if (t := load_trace(trace_dir, r["case_id"])) is None or t["status"] not in FINISHED]
    print(f"{len(requests) - len(todo)} cases already finished; running {len(todo)} with {model} (effort={effort})")
    sem = asyncio.Semaphore(concurrency)
    spent, done, start = 0.0, 0, time.monotonic()

    async def one(row: dict) -> None:
        nonlocal spent, done
        async with sem:
            try:
                result = await run_case(client, context(row), model=model, effort=effort)
            except Exception as e:  # one broken case must not stop the other 499
                result = {"case_id": row["case_id"], "model": model, "plan": None, "status": "error",
                          "error": f"{type(e).__name__}: {e}", "usage": {"calls": 0}}
        (trace_dir / f"{row['case_id']}.json").write_text(json.dumps(result, ensure_ascii=False, default=str),
                                                          encoding="utf-8")
        spent += cost_usd(model, result["usage"])
        done += 1
        print(f"[{done}/{len(todo)}] {row['case_id']} {result['status']} calls={result['usage']['calls']} "
              f"spent=${spent:.3f} elapsed={time.monotonic() - start:.0f}s", flush=True)

    await asyncio.gather(*(one(r) for r in todo))


def rows_from_traces(requests: list[dict], trace_dir: Path) -> list[dict]:
    rows = []
    for r in requests:
        trace = load_trace(trace_dir, r["case_id"])
        rows.append(plan_to_row(r["case_id"], trace["plan"] if trace else None, float(r["budget_usd"])))
    return rows


def write_output(requests: list[dict], trace_dir: Path, out: Path) -> dict:
    write_csv(rows_from_traces(requests, trace_dir), out, [r["case_id"] for r in requests])
    statuses: dict[str, int] = {}
    for r in requests:
        trace = load_trace(trace_dir, r["case_id"])
        status = trace["status"] if trace else "missing"
        statuses[status] = statuses.get(status, 0) + 1
    return statuses
