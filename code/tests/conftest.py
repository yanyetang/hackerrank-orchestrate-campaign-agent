from agent.data import DATASET, CaseContext, load_requests


def make_ctx(case_id: str, sample: bool = False) -> CaseContext:
    name = "sample_marketing_requests.csv" if sample else "marketing_requests.csv"
    row = next(r for r in load_requests(DATASET / name) if r["case_id"] == case_id)
    return CaseContext(case_id=row["case_id"], campaign_id=row["campaign_id"], as_of=row["as_of"], request=row)
