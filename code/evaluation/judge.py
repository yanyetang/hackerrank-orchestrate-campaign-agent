"""LLM judge: reads the request, the evidence the agent retrieved, and its plan, and grades the three review areas."""

import json

import anthropic

from agent.data import CaseContext

SCHEMA_PART = {"type": "object", "properties": {"verdict": {"enum": ["pass", "weak", "fail"]}, "reason": {"type": "string"}},
               "required": ["verdict", "reason"], "additionalProperties": False}
SCHEMA = {"type": "object", "properties": {"evidence": SCHEMA_PART, "reasoning": SCHEMA_PART, "decision": SCHEMA_PART},
          "required": ["evidence", "reasoning", "decision"], "additionalProperties": False}

SYSTEM = """\
You review a marketing agent's budget plan for one client request. You see the request, the evidence the agent \
retrieved with its tools (already filtered to the as_of cutoff, with computed metrics), automated check notes, and \
the final plan. Plans are deliberately concise: judge whether they are correct and supported, not how much they \
explain. Grade three areas:
- evidence: did it retrieve the right records for this case and question, and do its citations point to them?
- reasoning: do the metrics match the retrieved records; do creative and comparison claims follow from the evidence \
  (an element gets credit only when a test isolates it); does a proposed test fit the question, with cost and timing \
  when the request gives them?
- decision: does the plan follow the objective and respect eligibility, budget, caps and the secondary limit, and \
  does it answer what the question asked?
Verdicts:
- fail: something is wrong: a number contradicts the records, a rule is broken, the funding choice is worse than an \
  available option on the client's objective, a claim is contradicted by the evidence, or the question's main ask \
  is not addressed at all.
- weak: correct, but a specific item the question explicitly asked for is missing or only implied.
- pass: correct and supported. Brevity, unexplained leftover budget that follows from caps, and missing \
  nice-to-have detail are not reasons to mark down.
Give one specific sentence per area, citing IDs or numbers. Check a claim against the evidence before calling it \
wrong."""

MAX_EVIDENCE_CHARS = 24000


def _evidence_text(trace: dict) -> str:
    parts = []
    for m in trace.get("messages", []):
        if isinstance(m["content"], list):
            for b in m["content"]:
                if b.get("type") == "tool_result":
                    content = b.get("content")
                    text = content if isinstance(content, str) else " ".join(
                        x.get("text", "[image]") for x in content if isinstance(x, dict))
                    parts.append(text)
    text = "\n".join(parts)
    return text if len(text) <= MAX_EVIDENCE_CHARS else text[:MAX_EVIDENCE_CHARS] + " …[truncated]"


async def judge_case(client, trace: dict, ctx: CaseContext, checks: dict, model: str, effort: str = "low") -> dict:
    notes = {k: checks[k]["notes"] for k in ("evidence", "reasoning", "decision")}
    user = (f"Request:\n{json.dumps(ctx.request, ensure_ascii=False)}\n\n"
            f"Tools called: {[c['name'] for c in trace.get('tool_calls', [])]}\n\n"
            f"Evidence retrieved:\n{_evidence_text(trace)}\n\n"
            f"Automated check notes: {json.dumps(notes, ensure_ascii=False)}\n\n"
            f"Final plan (status {trace.get('status')}):\n{json.dumps(trace.get('plan'), ensure_ascii=False)}")
    try:
        response = await client.messages.create(
            model=model, max_tokens=16000, system=SYSTEM, messages=[{"role": "user", "content": user}],
            output_config={"effort": effort, "format": {"type": "json_schema", "schema": SCHEMA}},
        )
    except (anthropic.APIStatusError, anthropic.APIConnectionError) as e:
        return {"error": str(e), "model": model, "usage": {"calls": 1}}
    text = next((b.text for b in response.content if b.type == "text"), "{}")
    usage = {k: getattr(response.usage, k, 0) or 0 for k in
             ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")}
    usage["calls"] = 1
    try:
        grades = json.loads(text)
    except json.JSONDecodeError:
        grades = {}
    if not all(a in grades for a in ("evidence", "reasoning", "decision")):
        grades = {"error": f"no usable grades (stop_reason {response.stop_reason})"}
    return {**grades, "model": model, "usage": usage}
