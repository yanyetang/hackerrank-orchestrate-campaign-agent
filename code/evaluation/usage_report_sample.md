# Token usage and cost

Run: `sample-haiku-v5` — the full scored run that produced the submitted `output.csv` (37 requests), plus the evaluator's LLM judge calls on the same traces.

Provider: Anthropic (Claude API). Prices per million tokens: `claude-haiku-5-5` $0.10 input / $0.50 output. Cache writes bill at 1.25x input, cache reads at 0.1x input.

| Model | Role | Calls | Input (uncached) | Cache write | Cache read | Output | Total tokens | Est. cost (USD) |
|---|---|---|---|---|---|---|---|---|
| `claude-haiku-5-5` | agent | 106 | 286 | 598,076 | 691,412 | 216,917 | 1,506,691 | 0.1902 |
| **Total** | | 106 | 286 | 598,076 | 691,412 | 216,917 | 1,506,691 | 0.1902 |

- Average per request: 40,721 tokens, 2.86 model calls, $0.00514.
- Estimated total cost: $0.1902.
