import asyncio
import json

import agent.runner as runner
from agent.data import DATASET, load_requests


def test_one_crashing_case_does_not_stop_the_run(tmp_path, monkeypatch):
    requests = load_requests(DATASET / "sample_marketing_requests.csv")[:3]

    async def fake_run_case(client, ctx, model, effort):
        if ctx.case_id == requests[1]["case_id"]:
            raise RuntimeError("unexpected")
        return {"case_id": ctx.case_id, "status": "ok", "plan": None, "usage": {"calls": 1}}

    monkeypatch.setattr(runner, "run_case", fake_run_case)
    asyncio.run(runner.run_all(None, requests, tmp_path, "claude-haiku-5-5", "low", 2))
    statuses = {p.stem: json.loads(p.read_text())["status"] for p in tmp_path.glob("*.json")}
    assert statuses == {requests[0]["case_id"]: "ok", requests[1]["case_id"]: "error", requests[2]["case_id"]: "ok"}
