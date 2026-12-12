# Campaign budget agent

A tool-using Claude agent that answers each marketing request in `dataset/marketing_requests.csv` with a budget plan: which ads to fund, in which placements, how much, plus the metrics, creative recommendations, A/B findings or proposed tests, citations and a rationale. An evaluator reviews every case from evidence retrieval to the final decision.

## Setup

Requires Python 3.14+, [uv](https://docs.astral.sh/uv/), and `ffmpeg`/`ffprobe` on the PATH (for video frames).

```bash
cd code && uv sync && cd ..
echo "ANTHROPIC_API_KEY=sk-ant-..." > .env      # repository root; never committed or packaged
```

The code expects the challenge checkout layout: `dataset/` next to `code/`.

## Reproduce `output.csv`

From the repository root:

```bash
uv run --project code python code/main.py                     # 500 scored requests -> output.csv
```

The submitted file came from the run `scored-haiku-v5` (`claude-haiku-5-5`, effort `medium`, 8 cases in parallel, about 20 minutes, about $2). In that run 5 cases ended `checker_failed` because Claude wrapped part of its plan in a malformed JSON string; after fixing the decoder (`normalize_plan`), those 5 cases were rerun with `--cases` and the CSV rebuilt from all 500 traces with `--replay`. All 500 final plans passed the checker. A live run calls the API and is **not deterministic** (see below). To rebuild the exact submitted CSV from the packaged traces, with no API key:

```bash
uv run --project code python code/main.py --run-name scored-haiku-v5 --replay
```

Other options: `--sample` (the 37 sample requests, written to `code/runs/sample_output.csv`), `--cases case_36 case_37`, `--limit N`, `--model`, `--effort`, `--concurrency`. Runs resume: a case whose trace already finished is skipped.

## Reproduce the evaluation

```bash
uv run --project code python code/evaluation/main.py --run scored-haiku-v5      # evaluation.md + usage_report.md
uv run --project code python code/evaluation/calibrate.py                       # judge_calibration.md
uv run --project code python code/evaluation/sample_score.py code/runs/sample_output.csv   # vs worked answers
uv run --project code pytest code/tests                                          # unit tests
```

## How the agent works

```
code/main.py            CLI: run, resume, replay
code/agent/data.py      read-only SQLite access, CaseContext (case, campaign, as_of, request)
code/agent/visibility.py what is known at as_of: visible reports, pending vs confirmed, active ad limits
code/agent/tools.py     the evidence tools + submit_plan schema
code/agent/metrics.py   primary metric per objective (cost per outcome, outcomes, net value)
code/agent/media.py     images and ffmpeg video frames for the model to look at
code/agent/prompts.py   system prompt (decision rules + one worked sample for format)
code/agent/loop.py      the agent loop
code/agent/checker.py   deterministic plan checks fed back to the model
code/agent/runner.py    concurrency, traces, CSV assembly
```

**Tools.** Claude decides what to look at through ten tools: `get_request`, `get_brief`, `list_scopes`, `get_delivery_metrics`, `list_ab_tests`, `get_video_segments`, `view_creative` (images, and video frames at chosen timestamps), `get_peer_ads`, `estimate_test_cost`, and `submit_plan`. Every tool is bound to one case and its `as_of` cutoff by the loop, not by the model, so the model can't read another case or later evidence. Tools do all arithmetic (cost per outcome, net value, pooled A/B arms, rates from numerator/denominator, test cost and timing) and attach the source record ID to every number, so the model reasons over correct values and cites real records.

**Cutoff rules** (`visibility.py`, unit-tested against the worked samples): a report counts only if `reported_on <= as_of`; the newest visible report wins; a null count that settles after `as_of` is *pending*; a settle date that passed without a published report is *unavailable*; an ad limit applies only if both reported and effective by `as_of`; a zero denominator is unavailable; a zero count is a measured zero.

**Loop.** A hand-written tool-use loop (`loop.py`): send the conversation, run every requested tool, return all results in one message, repeat until `submit_plan` (max 20 turns). The system prompt and tool definitions are identical for every case and cached (most input tokens are cache reads).

**Checker with feedback.** On `submit_plan`, `checker.py` verifies: allocations are whole dollars; allocations + unallocated = budget; only eligible scopes of this case and campaign ads; scope caps and active ad limits; funded ad+scope pairs don't fail the secondary limit; every cited source was returned by a tool in this case; JSON shapes. Errors go back to Claude as a tool error and it fixes the plan (up to two retries). The checker never edits a plan; it only decodes JSON-wrapping slips (an array sent as a string, or fields that spilled into it). All 37 official worked plans pass the checker.

**How it uses comparisons.** `list_ab_tests` returns completed tests that include this case's deliveries and were reported by `as_of`, with what changed, what was held fixed, and pooled spend, outcomes and secondary counts per arm. The prompt tells the agent to credit a specific element only when the test isolates it, to report both arms on the primary and secondary metrics, to say whether the result changes the booking, and to mark a test "analyzed" only when it is a recorded test (recorded comparison and arm IDs). When more evidence would change the decision, it proposes a test with arms, what varies, what is held fixed, and a decision rule, and uses `estimate_test_cost` for cost and timing when the request gives prices or a date. Video segment metrics suggest what to test; qualifying outcomes decide what to fund.

**Allocation rules** (from comparing early runs with the worked samples): rank qualifying ad+scope pairs on the client's objective and fill each up to its binding limit (scope cap, ad limit, budget left); past spend is evidence, not a cap; when an ad hits its own limit, the scope's leftover room can go to the next-best qualifying ad; what-if questions are analysis, not booking gates.

## How the evaluator reviews decisions

`code/evaluation/main.py` reviews each case's trace in two layers and writes one verdict per case to `evaluation/evaluation.md`:

1. **Automated checks** (`checks.py`). *Evidence*: brief, scopes and delivery metrics retrieved; A/B tests looked up when the case has them; a creative inspected when the question is about one; every cited source actually returned by a tool. *Reasoning*: every metric in `decision_metrics` matches the tool-computed value for that ad and scope (single delivery or pooled), and nothing pending is called confirmed; analyzed comparisons use recorded test and arm IDs and have a finding; proposed tests state what's held fixed and a decision rule. *Decision*: the plan checker.
2. **LLM judge** (`judge.py`, `claude-haiku-5-5`, effort high) grades evidence, reasoning and decision with a reason. Before trusting it, `calibrate.py` had candidate judges grade the 37 official worked plans. The first rubric failed most official plans for being brief; after rewriting it to grade correctness, Haiku (high effort) graded 35/37 official plans without any fail, beating Sonnet (22/37) at a tenth of the cost (`evaluation/judge_calibration.md`). A judge "fail" lowers a verdict; its "weak" is shown as advice.

Overall verdict: FAIL if the decision check fails; WEAK if another automated check fails or the judge fails an area; otherwise PASS.

During development, `sample_score.py` compared sample-run plans with the worked answers (case_01 excluded, since its worked plan is the prompt's format example). Final sample run: 36/36 exact allocations, 100% matching analyzed and proposed comparisons, about 60% citation overlap.

## Tried and not adopted

- **A checker rule for quoted copy.** The judge found plans quoting ad text that isn't in the ad. A rule requiring quoted copy to appear in the catalog passed all official plans but would have rejected many correct plans, because agents also quote text printed inside images and video frames, which the checker can't read. Only what code can verify exactly is enforced in code.
- **Prompt rules for creative grounding, runnable test proposals and checked rankings (v6).** On the 37 samples the judge graded v6 no better than v5 (reasoning 25 vs 27 pass), within run-to-run noise, so the submission keeps the v5 prompt.

## Cost and nondeterminism

- Token and cost totals for the submitted run and its evaluation are in `evaluation/usage_report.md`. Haiku 5.5 costs $0.10 / $0.50 per million input / output tokens; the full run costs about $2 and the judge about $1.
- Live runs are nondeterministic: the model chooses tools and wording differently each time. Across repeated sample runs the allocations were stable (36/36 exact in each of the last three), while the cited sources varied (citation overlap 0.55 to 0.63). `--replay` reproduces the submitted CSV exactly from the traces in `traces/scored-haiku-v5/`.
- If a case can't produce a plan (API error or no submission), its row leaves the whole budget unallocated with empty arrays, so the CSV always has one row per request.
