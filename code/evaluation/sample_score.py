"""Local score: compare the agent's sample plans with the worked answers in dataset/sample_output.csv.

    uv run --project code python code/evaluation/sample_score.py [pred.csv]

case_01 is excluded from the mean: its worked plan is the format example in the system prompt.
"""

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent.data import DATASET  # noqa: E402

EXCLUDED = {"case_01"}


def _jaccard(a: set, b: set) -> float:
    return 1.0 if not a and not b else len(a & b) / len(a | b)


def _allocs(row: dict) -> set:
    return {(a["ad_variant_id"], a["scope"]["scope_id"], round(float(a["allocation_usd"])))
            for a in json.loads(row["allocations_json"])}


def score_case(pred: dict, gold: dict) -> dict:
    pa, ga = _allocs(pred), _allocs(gold)
    analyzed = lambda r: {c["comparison_id"] for c in json.loads(r["comparisons_json"]) if c["status"] == "analyzed"}
    proposed = lambda r: any(c["status"] == "proposed" for c in json.loads(r["comparisons_json"]))
    refs = lambda r: {x["source_id"] for x in json.loads(r["evidence_refs_json"])}
    return {
        "alloc_exact": pa == ga,
        "alloc_pairs": _jaccard({x[:2] for x in pa}, {x[:2] for x in ga}),
        "unallocated_match": abs(float(pred["unallocated_budget_usd"]) - float(gold["unallocated_budget_usd"])) <= 1,
        "comparisons": _jaccard(analyzed(pred), analyzed(gold)),
        "proposed_match": proposed(pred) == proposed(gold),
        "refs": _jaccard(refs(pred), refs(gold)),
    }


def main(pred_path: Path) -> None:
    gold = {r["case_id"]: r for r in csv.DictReader(open(DATASET / "sample_output.csv", encoding="utf-8"))}
    preds = {r["case_id"]: r for r in csv.DictReader(open(pred_path, encoding="utf-8"))}
    scores = {cid: score_case(preds[cid], gold[cid]) for cid in gold if cid in preds}
    keys = list(next(iter(scores.values())).keys())
    print("case_id    " + " ".join(f"{k:>17}" for k in keys))
    for cid, s in scores.items():
        mark = " (excluded)" if cid in EXCLUDED else ""
        print(f"{cid:<10} " + " ".join(f"{float(s[k]):>17.2f}" for k in keys) + mark)
    counted = [s for cid, s in scores.items() if cid not in EXCLUDED]
    print(f"mean over {len(counted)}: " + " ".join(f"{k}={sum(float(s[k]) for s in counted) / len(counted):.2f}"
                                                 for k in keys))


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "runs" / "sample_output.csv")
