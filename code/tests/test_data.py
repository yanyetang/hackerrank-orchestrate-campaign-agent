from agent.data import DATASET, brief_path, load_requests, query


def test_query_reads_case_scopes():
    rows = query(
        "case_scopes",
        "select scope_id, max_spend_usd from case_scopes where case_id=? order by scope_id",
        "case_01",
    )
    assert rows == [
        {"scope_id": "scope_110", "max_spend_usd": 70.0},
        {"scope_id": "scope_29", "max_spend_usd": 110.0},
    ]


def test_load_requests_counts():
    assert len(load_requests(DATASET / "marketing_requests.csv")) == 500
    assert len(load_requests(DATASET / "sample_marketing_requests.csv")) == 37


def test_brief_path_finds_starbucks():
    assert brief_path("campaign_03").name == "starbucks.md"
