# Token usage and cost

Run: `sample-haiku-v4` — the full scored run that produced the submitted `output.csv` (37 requests), plus the evaluator's LLM judge calls on the same traces.

Provider: Anthropic (Claude API). Prices per million tokens: `claude-haiku-5-5` $0.10 input / $0.50 output. Cache writes bill at 1.25x input, cache reads at 0.1x input.

| Model | Role | Calls | Input (uncached) | Cache write | Cache read | Output | Total tokens | Est. cost (USD) |
|---|---|---|---|---|---|---|---|---|
| `claude-haiku-5-5` | agent, judge | 156 | 354,326 | 317,455 | 1,234,987 | 282,442 | 2,189,210 | 0.2287 |
| **Total** | | 156 | 354,326 | 317,455 | 1,234,987 | 282,442 | 2,189,210 | 0.2287 |

- Average per request: 59,168 tokens, 4.22 model calls, $0.00618.
- Estimated total cost: $0.2287.
