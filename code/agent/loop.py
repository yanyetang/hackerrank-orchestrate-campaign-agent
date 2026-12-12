"""The agent loop: call Claude, run the tools it asks for, repeat until it submits a plan that passes the checker."""

import json

import anthropic

from agent.checker import check_plan, normalize_plan, retrieved_ids_from
from agent.data import CaseContext
from agent.prompts import SYSTEM_PROMPT, first_message
from agent.tools import TOOL_SCHEMAS, ToolError, run_tool

NUDGE = "You have not called submit_plan. Call submit_plan now with your full plan."


def _block_to_dict(block) -> dict:
    if isinstance(block, dict):
        return block
    if hasattr(block, "model_dump"):
        return block.model_dump(exclude_none=True)
    return dict(vars(block))


def _for_trace(messages: list) -> list:
    """JSON-safe copy of the conversation with image data replaced by a placeholder."""
    def clean(block):
        block = _block_to_dict(block)
        if block.get("type") == "image":
            return {"type": "image", "omitted": True}
        if block.get("type") == "tool_result" and isinstance(block.get("content"), list):
            return {**block, "content": [clean(b) for b in block["content"]]}
        return block

    return [{"role": m["role"], "content": m["content"] if isinstance(m["content"], str)
             else [clean(b) for b in m["content"]]} for m in messages]


async def run_case(client, ctx: CaseContext, model: str, effort: str, max_turns: int = 20, max_fixes: int = 2) -> dict:
    messages: list = [{"role": "user", "content": first_message(ctx)}]
    usage = {"calls": 0, "input_tokens": 0, "output_tokens": 0, "cache_read_input_tokens": 0,
             "cache_creation_input_tokens": 0}
    result = {"case_id": ctx.case_id, "model": model, "effort": effort, "plan": None, "status": "no_submit",
              "checker_errors": [], "tool_calls": [], "usage": usage}
    retrieved: set[str] = set()
    fixes = nudged = 0

    for _ in range(max_turns):
        try:
            response = await client.messages.create(
                model=model, max_tokens=16000, system=SYSTEM_PROMPT, tools=TOOL_SCHEMAS, messages=list(messages),
                cache_control={"type": "ephemeral"}, output_config={"effort": effort},
            )
        except anthropic.RateLimitError as e:
            result.update(status="api_error", error=f"rate limited: {e}")
            break
        except anthropic.APIStatusError as e:
            result.update(status="api_error", error=f"HTTP {e.status_code}: {e}")
            break
        except anthropic.APIConnectionError as e:
            result.update(status="api_error", error=f"connection: {e}")
            break

        usage["calls"] += 1
        for key in ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"):
            usage[key] += getattr(response.usage, key, 0) or 0
        messages.append({"role": "assistant", "content": response.content})

        tool_uses = [b for b in response.content if b.type == "tool_use"]
        if not tool_uses:
            if response.stop_reason == "refusal":
                result.update(status="api_error", error="refusal")
                break
            if nudged:
                break
            nudged = 1
            messages.append({"role": "user", "content": NUDGE})
            continue

        results, done = [], False
        for block in tool_uses:
            args = block.input if isinstance(block.input, dict) else json.loads(block.input)
            result["tool_calls"].append({"name": block.name, "input": args if block.name != "submit_plan" else "..."})
            if block.name == "submit_plan":
                args = normalize_plan(args)
                errors = check_plan(ctx, args, retrieved)
                result.update(plan=args, checker_errors=errors)
                if not errors:
                    result["status"], done = "ok", True
                elif fixes >= max_fixes:
                    result["status"], done = "checker_failed", True
                else:
                    fixes += 1
                    results.append({"type": "tool_result", "tool_use_id": block.id, "is_error": True,
                                    "content": "Plan rejected. Fix these and call submit_plan again:\n- "
                                               + "\n- ".join(errors)})
                continue
            try:
                content = run_tool(ctx, block.name, args)
                retrieved |= retrieved_ids_from(content)
                results.append({"type": "tool_result", "tool_use_id": block.id, "content": content})
            except ToolError as e:
                results.append({"type": "tool_result", "tool_use_id": block.id, "is_error": True, "content": str(e)})
        if done:
            break
        messages.append({"role": "user", "content": results})

    result["messages"] = _for_trace(messages)
    return result
