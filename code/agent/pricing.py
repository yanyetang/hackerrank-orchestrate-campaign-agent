"""USD per million tokens (Anthropic first-party prices, from the claude-api reference cached 2026-10-06).

Cache writes (5-minute TTL) bill at 1.25x input and cache reads at 0.1x input.
"""

PRICES = {
    "claude-haiku-5-5": {"input": 0.10, "output": 0.50},
    "claude-sonnet-5-5": {"input": 2.00, "output": 10.00},
    "claude-opus-5-5": {"input": 4.00, "output": 20.00},
}


def cost_usd(model: str, usage: dict) -> float:
    p = PRICES[model]
    return (usage.get("input_tokens", 0) * p["input"]
            + usage.get("cache_creation_input_tokens", 0) * p["input"] * 1.25
            + usage.get("cache_read_input_tokens", 0) * p["input"] * 0.1
            + usage.get("output_tokens", 0) * p["output"]) / 1_000_000
