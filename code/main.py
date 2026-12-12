"""Campaign budget agent: one plan per marketing request.

    uv run --project code python code/main.py                 # 500 scored requests -> output.csv
    uv run --project code python code/main.py --sample        # 37 sample requests -> code/runs/sample_output.csv
    uv run --project code python code/main.py --replay        # rebuild the CSV from saved traces, no API calls
"""

import argparse
import asyncio
from pathlib import Path

from dotenv import load_dotenv

from agent.data import DATASET, load_requests
from agent.runner import run_all, write_output

CODE = Path(__file__).resolve().parent
ROOT = CODE.parent


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--sample", action="store_true", help="run the 37 sample requests instead of the 500 scored ones")
    p.add_argument("--cases", nargs="*", help="only these case IDs")
    p.add_argument("--limit", type=int, help="only the first N requests")
    p.add_argument("--model", default="claude-haiku-5-5")
    p.add_argument("--effort", default="medium", choices=["low", "medium", "high", "xhigh", "max"])
    p.add_argument("--concurrency", type=int, default=8)
    p.add_argument("--run-name", help="trace folder name under code/traces (default: <dataset>-<model>)")
    p.add_argument("--replay", action="store_true", help="write the CSV from existing traces without calling the API")
    p.add_argument("--out", type=Path, help="CSV path (default: output.csv, or code/runs/sample_output.csv)")
    return p.parse_args()


def main() -> None:
    args = parse_args()
    dataset = "sample" if args.sample else "scored"
    requests = load_requests(DATASET / ("sample_marketing_requests.csv" if args.sample else "marketing_requests.csv"))
    if args.cases:
        requests = [r for r in requests if r["case_id"] in set(args.cases)]
    if args.limit:
        requests = requests[: args.limit]
    trace_dir = CODE / "traces" / (args.run_name or f"{dataset}-{args.model}")
    out = args.out or (CODE / "runs" / "sample_output.csv" if args.sample else ROOT / "output.csv")

    if not args.replay:
        load_dotenv(ROOT / ".env")
        import anthropic

        client = anthropic.AsyncAnthropic(max_retries=6)
        asyncio.run(run_all(client, requests, trace_dir, args.model, args.effort, args.concurrency))

    statuses = write_output(requests, trace_dir, out)
    print(f"wrote {out} ({len(requests)} rows) statuses={statuses}")


if __name__ == "__main__":
    main()
