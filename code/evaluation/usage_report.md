# Token usage and cost

Run: `scored-haiku-v5` — the full scored run that produced the submitted `output.csv` (500 requests), plus the evaluator's LLM judge calls on the same traces.

Provider: Anthropic (Claude API). Prices per million tokens: `claude-haiku-5-5` $0.10 input / $0.50 output. Cache writes bill at 1.25x input, cache reads at 0.1x input.

| Model | Role | Calls | Input (uncached) | Cache write | Cache read | Output | Total tokens | Est. cost (USD) |
|---|---|---|---|---|---|---|---|---|
| `claude-haiku-5-5` | agent, judge | 1,845 | 2,852,474 | 6,096,849 | 7,383,021 | 3,018,621 | 19,350,965 | 2.6305 |
| **Total** | | 1,845 | 2,852,474 | 6,096,849 | 7,383,021 | 3,018,621 | 19,350,965 | 2.6305 |

- Average per request: 38,702 tokens, 3.69 model calls, $0.00526.
- Estimated total cost: $2.6305.
