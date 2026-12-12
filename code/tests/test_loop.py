import asyncio
from types import SimpleNamespace as NS

from conftest import make_ctx

from agent.loop import run_case

CTX = make_ctx("case_01", sample=True)

GOOD = {
    "allocations": [{"ad_variant_id": "ad_12", "scope": {"scope_id": "scope_110"}, "allocation_usd": 55},
                    {"ad_variant_id": "ad_13", "scope": {"scope_id": "scope_29"}, "allocation_usd": 110}],
    "unallocated_budget_usd": 15, "decision_metrics": [], "creative_recommendations": [], "comparisons": [],
    "evidence_refs": [{"source_id": "case_01", "detail": "budget"}], "rationale": "ok",
}
BAD = {**GOOD, "unallocated_budget_usd": 0}


def usage():
    return NS(input_tokens=100, output_tokens=10, cache_read_input_tokens=0, cache_creation_input_tokens=0)


def tool_use(i, name, args):
    return NS(content=[NS(type="tool_use", id=f"t{i}", name=name, input=args)], stop_reason="tool_use", usage=usage())


class FakeClient:
    def __init__(self, script):
        self.script, self.requests = list(script), []
        self.messages = NS(create=self.create)

    async def create(self, **kwargs):
        self.requests.append(kwargs)
        return self.script.pop(0)


def test_loop_runs_tool_then_accepts_plan():
    client = FakeClient([tool_use(1, "list_scopes", {}), tool_use(2, "submit_plan", GOOD)])
    result = asyncio.run(run_case(client, CTX, model="m", effort="low"))
    assert result["status"] == "ok"
    assert result["plan"]["unallocated_budget_usd"] == 15
    assert result["usage"]["calls"] == 2 and result["usage"]["input_tokens"] == 200


def test_loop_returns_checker_errors_to_model():
    client = FakeClient([tool_use(1, "submit_plan", BAD), tool_use(2, "submit_plan", GOOD)])
    result = asyncio.run(run_case(client, CTX, model="m", effort="low"))
    assert result["status"] == "ok"
    last_user = client.requests[1]["messages"][-1]["content"][0]
    assert last_user["type"] == "tool_result" and last_user["is_error"] is True
    assert "budget" in str(last_user["content"]).lower()


def test_loop_gives_up_after_max_fixes():
    client = FakeClient([tool_use(i, "submit_plan", BAD) for i in range(3)])
    result = asyncio.run(run_case(client, CTX, model="m", effort="low", max_fixes=2))
    assert result["status"] == "checker_failed" and result["plan"] == BAD


def test_loop_tool_error_is_reported():
    client = FakeClient([tool_use(1, "get_video_segments", {"delivery_id": "nope"}), tool_use(2, "submit_plan", GOOD)])
    asyncio.run(run_case(client, CTX, model="m", effort="low"))
    result_block = client.requests[1]["messages"][-1]["content"][0]
    assert result_block["is_error"] is True


def test_loop_no_submit():
    end = NS(content=[NS(type="text", text="done")], stop_reason="end_turn", usage=usage())
    client = FakeClient([end, end])
    result = asyncio.run(run_case(client, CTX, model="m", effort="low"))
    assert result["status"] == "no_submit" and result["plan"] is None
