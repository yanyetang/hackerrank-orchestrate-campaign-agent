# Token usage and cost

Run: `scored-haiku-v4` — the full scored run that produced the submitted `output.csv` (500 requests), plus the evaluator's LLM judge calls on the same traces.

Provider: Anthropic (Claude API). Prices per million tokens: `claude-haiku-5-5` $0.10 input / $0.50 output. Cache writes bill at 1.25x input, cache reads at 0.1x input.

| Model | Role | Calls | Input (uncached) | Cache write | Cache read | Output | Total tokens | Est. cost (USD) |
|---|---|---|---|---|---|---|---|---|
| `claude-haiku-5-5` | agent, judge | 1,941 | 2,850,694 | 6,297,854 | 8,493,635 | 3,216,473 | 20,858,656 | 2.7655 |
| **Total** | | 1,941 | 2,850,694 | 6,297,854 | 8,493,635 | 3,216,473 | 20,858,656 | 2.7655 |

- Average per request: 41,717 tokens, 3.88 model calls, $0.00553.
- Estimated total cost: $2.7655.
