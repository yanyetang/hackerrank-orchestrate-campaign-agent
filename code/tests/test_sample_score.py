import csv

from agent.data import DATASET
from evaluation.sample_score import score_case

GOLD = {r["case_id"]: r for r in csv.DictReader(open(DATASET / "sample_output.csv", encoding="utf-8"))}
EMPTY = {"case_id": "case_02", "allocations_json": "[]", "unallocated_budget_usd": "171", "decision_metrics_json": "[]",
         "creative_recommendations_json": "[]", "comparisons_json": "[]", "evidence_refs_json": "[]", "rationale": ""}


def test_gold_against_itself_is_perfect():
    s = score_case(GOLD["case_02"], GOLD["case_02"])
    assert s["alloc_exact"] is True and s["alloc_pairs"] == 1.0 and s["unallocated_match"] is True
    assert s["refs"] == 1.0


def test_empty_plan_scores_zero():
    s = score_case(EMPTY, GOLD["case_02"])
    assert s["alloc_exact"] is False and s["alloc_pairs"] == 0.0 and s["refs"] == 0.0


def test_both_empty_allocations_match():
    gold_empty = next(r for r in GOLD.values() if r["allocations_json"] == "[]")
    pred = {**EMPTY, "unallocated_budget_usd": gold_empty["unallocated_budget_usd"]}
    s = score_case(pred, gold_empty)
    assert s["alloc_exact"] is True and s["alloc_pairs"] == 1.0
