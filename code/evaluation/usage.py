"""Token and cost totals for a run, from the usage recorded in each trace (and the judge's calls)."""

from agent.pricing import PRICES, cost_usd

KEYS = ("calls", "input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")


def usage_summary(traces: list[dict], judge: list[dict]) -> dict:
    """judge: list of {"model": ..., "usage": {...}} for evaluator LLM calls."""
    models: dict[str, dict] = {}
    for role, items in (("agent", traces), ("judge", judge)):
        for t in items:
            m = models.setdefault(t["model"], {**{k: 0 for k in KEYS}, "roles": set()})
            m["roles"].add(role)
            for k in KEYS:
                m[k] += t["usage"].get(k, 0) or 0
    for name, m in models.items():
        m["cost_usd"] = cost_usd(name, m) if name in PRICES else None
        m["roles"] = sorted(m["roles"])
    total = {k: sum(m[k] for m in models.values()) for k in KEYS}
    total["cost_usd"] = sum(m["cost_usd"] or 0 for m in models.values())
    return {"requests": len(traces), "models": models, "total": total}


def _tokens(m: dict) -> int:
    return m["input_tokens"] + m["output_tokens"] + m["cache_read_input_tokens"] + m["cache_creation_input_tokens"]


def usage_markdown(summary: dict, run_name: str) -> str:
    n = summary["requests"]
    lines = [
        "# Token usage and cost",
        "",
        f"Run: `{run_name}` — the full scored run that produced the submitted `output.csv` ({n} requests), "
        "plus the evaluator's LLM judge calls on the same traces.",
        "",
        "Provider: Anthropic (Claude API). Prices per million tokens: "
        + "; ".join(f"`{k}` ${v['input']:.2f} input / ${v['output']:.2f} output" for k, v in PRICES.items()
                    if k in summary["models"])
        + ". Cache writes bill at 1.25x input, cache reads at 0.1x input.",
        "",
        "| Model | Role | Calls | Input (uncached) | Cache write | Cache read | Output | Total tokens | Est. cost (USD) |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for name, m in summary["models"].items():
        lines.append(f"| `{name}` | {', '.join(m['roles'])} | {m['calls']:,} | {m['input_tokens']:,} | "
                     f"{m['cache_creation_input_tokens']:,} | {m['cache_read_input_tokens']:,} | {m['output_tokens']:,} | "
                     f"{_tokens(m):,} | {m['cost_usd']:.4f} |")
    t = summary["total"]
    lines.append(f"| **Total** | | {t['calls']:,} | {t['input_tokens']:,} | {t['cache_creation_input_tokens']:,} | "
                 f"{t['cache_read_input_tokens']:,} | {t['output_tokens']:,} | {_tokens(t):,} | {t['cost_usd']:.4f} |")
    if n:
        lines += [
            "",
            f"- Average per request: {_tokens(t) / n:,.0f} tokens, {t['calls'] / n:.2f} model calls, "
            f"${t['cost_usd'] / n:.5f}.",
            f"- Estimated total cost: ${t['cost_usd']:.4f}.",
        ]
    return "\n".join(lines) + "\n"
