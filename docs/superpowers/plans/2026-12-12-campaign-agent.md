# Campaign Budget Agent Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A tool-using Claude agent that writes one budget plan per request in `dataset/marketing_requests.csv` to `output.csv`, plus an evaluator, usage report and submission packaging.

**Architecture:** Pure-Python tools over the SQLite files compute every number as visible at `as_of` and tag it with source IDs. A hand-written tool-use loop lets Claude fetch evidence and call `submit_plan`. A deterministic checker validates the plan and sends errors back as a tool error (bounded retries). Traces are saved per case; the CSV, the evaluator and the usage report are all built from the traces.

**Tech Stack:** Python 3.12, `uv`, `anthropic` SDK (AsyncAnthropic, manual loop, top-level `cache_control`), `python-dotenv`, `pytest`, `ffmpeg` (video frames).

**Spec:** `docs/superpowers/specs/2026-12-12-campaign-agent-design.md`

## Global Constraints

- Code lives in `code/`; `uv` project at `code/pyproject.toml`; run from the repo root as `uv run --project code python code/main.py`.
- Never write to `dataset/`. Never edit `output.csv` by hand.
- `output.csv` header, exactly: `case_id,allocations_json,unallocated_budget_usd,decision_metrics_json,creative_recommendations_json,comparisons_json,evidence_refs_json,rationale`. UTF-8, LF, compact single-line JSON, exactly 500 rows.
- Each `_json` cell is an array of objects; `null` for pending/undefined, `0` for a measured zero. Field shapes follow `dataset/output_json.md`.
- API key read from `.env` at the repo root via `python-dotenv`; never logged, never packaged.
- Models: develop on `claude-haiku-5-5` ($0.10 / $0.50 per MTok). `claude-sonnet-5-5` ($2 / $10) only if the sample-run cost projects the 500-case run under ~$12. Use only these exact IDs. Thinking: leave adaptive (default); set `output_config={"effort": ...}` explicitly; `tool_choice` stays `auto` (forced tool choice is a 400 on 5.5 models).
- Commits on branch `solution`, under the participant's name only, no `Co-Authored-By` trailer.
- Every user turn gets a `log.txt` entry (AGENTS.md format).

## Review Focus

1. A report published after `as_of` (e.g. `secondary-report_05`, reported 2026-06-08, for case_01 with `as_of` 2026-06-05) must never reach the model or the plan. Owner: Task 2 tests, Task 4 citation check.
2. An ad limit announced before `as_of` but effective after it (`ad-limit_420`: effective 2026-07-19, reported 2026-07-15) must not cap today's allocation. Owner: Task 2.
3. The model submitting allocations whose sum exceeds the budget, a scope cap, or an ad limit, or funding an ineligible scope / another campaign's ad. Owner: Task 4 checker tests.
4. The model never calling `submit_plan` (turn cap reached) or the API failing for one case. The run must still write a row for every case (an empty-allocation fallback row, flagged in the trace) so the CSV has exactly 500 rows. Owner: Task 5.
5. Free-text JSON with newlines or quotes breaking the CSV. Owner: Task 5 CSV round-trip test.

---

### Task 1: Project setup and data access

**Files:**
- Create: `code/pyproject.toml`, `code/agent/__init__.py`, `code/agent/data.py`, `code/tests/conftest.py`, `code/tests/test_data.py`
- Modify: `code/main.py` (replace the starter stub later in Task 5; leave it now)

**Interfaces:**
- Produces:
  - `DATASET: pathlib.Path` (repo-root `dataset/`)
  - `query(db: str, sql: str, *params) -> list[dict]` (`db` is the file stem, e.g. `"case_scopes"`; rows as dicts; read-only connection `file:...?mode=ro`)
  - `load_requests(path: Path) -> list[dict]` (CSV rows, numeric fields left as strings)
  - `@dataclass(frozen=True) class CaseContext: case_id: str; campaign_id: str; as_of: str; request: dict`
  - `brief_path(campaign_id: str) -> Path` (scan `dataset/campaign_briefs/*.md` for the line containing `` `campaign_id` ``; cache the map)

- [ ] **Step 1:** `cd code && uv init --bare && uv add anthropic python-dotenv && uv add --dev pytest`. Create branch: `git checkout -b solution`.
- [ ] **Step 2: Write the failing tests** in `code/tests/test_data.py`:

```python
def test_query_reads_case_scopes():
    rows = query("case_scopes", "select scope_id, max_spend_usd from case_scopes where case_id=? order by scope_id", "case_01")
    assert rows == [{"scope_id": "scope_110", "max_spend_usd": 70.0}, {"scope_id": "scope_29", "max_spend_usd": 110.0}]

def test_load_requests_counts():
    assert len(load_requests(DATASET / "marketing_requests.csv")) == 500
    assert len(load_requests(DATASET / "sample_marketing_requests.csv")) == 37

def test_brief_path_finds_starbucks():
    assert brief_path("campaign_03").name == "starbucks.md"
```

- [ ] **Step 3:** Run `uv run --project code pytest code/tests/test_data.py -v` → FAIL (import error is acceptable only on this first task).
- [ ] **Step 4:** Implement `code/agent/data.py`.
- [ ] **Step 5:** Run the tests → PASS.
- [ ] **Step 6:** Commit `chore: uv project and dataset access`.

**Explain to participant:** why tools get a read-only connection, and why `CaseContext` is frozen and passed to every tool (the model can't pick a different case or cutoff).

---

### Task 2: Evidence visibility at `as_of` (**tdd-pair, build mode — participant implements**)

**Files:**
- Create: `code/agent/visibility.py` (Claude writes stubs only), `code/tests/test_visibility.py`

**Interfaces:**
- Produces (all pure functions, ISO date strings compare lexically):
  - `visible(reports: list[dict], as_of: str) -> list[dict]` — keep rows with `reported_on <= as_of`.
  - `latest_visible(reports: list[dict], as_of: str) -> dict | None` — of the visible rows (same delivery and metric/event), the one with the latest `reported_on`.
  - `outcome_value(report: dict | None, as_of: str) -> tuple[int | None, str]` — `(count, "confirmed")` when count is not null; `(None, "pending")` when count is null and `settles_on > as_of`; `(None, "unavailable")` otherwise or when `report` is None.
  - `secondary_value(report: dict | None, as_of: str) -> tuple[float | None, str]` — rate in percent, `round(num / den * 100, 2)`; `(None, "pending")` when numerator is null and `settles_on > as_of`; `(None, "unavailable")` for None, denominator 0, or null numerator with no future settle date.
  - `active_ad_limit(limits: list[dict], as_of: str) -> dict | None` — for one scope+ad: rows with `reported_on <= as_of` and `effective_on <= as_of`; the one with the latest `effective_on`.
  - `meets_limit(value: float | None, operator: str, limit: float) -> bool | None` — `None` when value is None; supports `"<="` and `">="`.

- [ ] **Step 1 (RED, all tests in one turn, build mode):** tests load real rows with `query(...)` and use values from the case_01 worked answer:

```python
AS_OF = "2026-06-05"  # case_01

def test_report_after_cutoff_is_invisible():
    rows = query("secondary_reports", "select * from secondary_reports where delivery_id='delivery_04'")
    assert [r["report_id"] for r in visible(rows, AS_OF)] == ["secondary-report_04"]

def test_latest_visible_is_pending_seattle_text():
    rows = query("secondary_reports", "select * from secondary_reports where delivery_id='delivery_04'")
    r = latest_visible(rows, AS_OF)
    assert r["report_id"] == "secondary-report_04"
    assert secondary_value(r, AS_OF) == (None, "pending")

def test_latest_visible_after_settlement():
    rows = query("secondary_reports", "select * from secondary_reports where delivery_id='delivery_04'")
    assert secondary_value(latest_visible(rows, "2026-06-08"), "2026-06-08") == (0.0, "confirmed")

def test_boston_video_uninstall_rate():
    r = query("secondary_reports", "select * from secondary_reports where report_id='secondary-report_01'")[0]
    assert secondary_value(r, AS_OF) == (12.0, "confirmed")

def test_rate_rounds_to_two_places():
    r = query("secondary_reports", "select * from secondary_reports where report_id='secondary-report_03'")[0]
    assert secondary_value(r, AS_OF) == (3.33, "confirmed")

def test_pending_outcome_then_settled():
    rows = query("outcome_reports", "select * from outcome_reports where delivery_id='delivery_820' and event='retained_eligible_fold8_switcher_order'")
    assert outcome_value(latest_visible(rows, "2026-03-22"), "2026-03-22") == (None, "pending")
    assert outcome_value(latest_visible(rows, "2026-03-24"), "2026-03-24") == (20, "confirmed")

def test_missing_report_is_unavailable():
    assert outcome_value(None, AS_OF) == (None, "unavailable")
    assert secondary_value(None, AS_OF) == (None, "unavailable")

def test_zero_denominator_is_unavailable():
    r = {"numerator": 0, "denominator": 0, "settles_on": None, "reported_on": "2026-06-01"}
    assert secondary_value(r, AS_OF) == (None, "unavailable")

def test_boston_text_limit_active_on_cutoff_day():
    rows = query("ad_limits", "select * from ad_limits where scope_id='scope_110' and ad_id='ad_12'")
    assert active_ad_limit(rows, "2026-06-05")["max_spend_usd"] == 55.0
    assert active_ad_limit(rows, "2026-06-04") is None

def test_announced_future_limit_not_active_yet():
    rows = query("ad_limits", "select * from ad_limits where scope_id='scope_1006' and ad_id='ad_117'")
    assert active_ad_limit(rows, "2026-07-16")["limit_id"] == "ad-limit_419"
    assert active_ad_limit(rows, "2026-07-19")["limit_id"] == "ad-limit_420"

def test_meets_limit():
    assert meets_limit(12.0, "<=", 10) is False
    assert meets_limit(4.0, "<=", 10) is True
    assert meets_limit(90.0, ">=", 88) is True
    assert meets_limit(None, "<=", 10) is None
```

- [ ] **Step 2:** Run `uv run --project code pytest code/tests/test_visibility.py -v`; each new test fails with "not implemented" (stubs raise `NotImplementedError`).
- [ ] **Step 3 (GREEN):** Participant implements; Claude briefs and reviews only.
- [ ] **Step 4:** Full suite passes. Commit tests+stubs first (on agreement), then the implementation, both under the participant's name.

---

### Task 3: Evidence tools

**Files:**
- Create: `code/agent/metrics.py`, `code/agent/media.py`, `code/agent/tools.py`, `code/tests/test_tools.py`

**Interfaces:**
- Consumes: Task 1 `query`, `CaseContext`, `brief_path`; Task 2 functions.
- Produces:
  - `TOOL_SCHEMAS: list[dict]` — Anthropic tool definitions (`name`, `description`, `input_schema`), deterministic order, `strict: true` with `additionalProperties: false`.
  - `run_tool(ctx: CaseContext, name: str, args: dict) -> list[dict]` — returns tool_result content blocks (`{"type":"text","text": json}` and, for creatives, `{"type":"image",...}`); raises `ToolError(msg)` for bad args (the loop turns it into `is_error: true`).
  - `delivery_rows(ctx: CaseContext, scope_id: str | None = None, ad_id: str | None = None) -> list[dict]` — used by the checker too.
  - `ToolError(Exception)`.

Tool set (args → returns; every number carries its source ID):

| Tool | Args | Returns |
|---|---|---|
| `get_request` | – | request row (budget, objective, success event, value/incentive terms, secondary metric/operator/limit, as_of, deadline, question) |
| `get_brief` | – | brief markdown |
| `list_scopes` | – | case scopes (scope_id, market, audience, platform/channel, device/os/language/age, eligible, max_spend_usd) + active ad limits per scope+ad (limit_id, max_spend_usd, remaining_capacity, reason) |
| `get_delivery_metrics` | `scope_id?`, `ad_id?` | per delivery: delivery_id, ad_id, scope_id, date, impressions, clicks, CTR, spend; funnel events (latest visible, report IDs); success-event outcome (value, status, report_id, measurement_definition); primary metric for the request objective; secondary (value, status, numerator, denominator, window_days, report_id, meets_limit) |
| `list_ab_tests` | – | comparisons with at least one arm delivery in the case's scopes and `reported_on <= as_of`; per arm: deliveries, changed_element, held_fixed, assignment_method, pooled spend/outcomes/secondary counts with the same visibility rules |
| `get_video_segments` | `delivery_id` | visible segments: id, mm:ss–mm:ss, ms bounds, retention %, CTA clicks |
| `view_creative` | `ad_id`, `timestamps_s?` (list of numbers) | ad copy, CTA, brand, source; image → image block; video → duration + one jpg frame per timestamp (default 0s, 3s, middle) via ffmpeg, cached under `code/.cache/frames/` (gitignored) |
| `get_peer_ads` | – | peer ads for the campaign with their deliveries, outcomes and `measurement_definition` |
| `estimate_test_cost` | `arm_costs_usd: list[number]`, `one_time_fees_usd?`, `budget_after_rollout_usd`, `delivery_days?`, `reporting_days?`, `start_date?`, `use_by_date?` | total cost, fits_budget, ready_date, ready_in_time |
| `submit_plan` | the output row fields (`allocations`, `unallocated_budget_usd`, `decision_metrics`, `creative_recommendations`, `comparisons`, `evidence_refs`, `rationale`) as objects/arrays | handled by the loop (Task 4), not `run_tool` |

Primary metric per objective (in `metrics.py`, `primary_metric(objective, spend, outcome, value_terms) -> dict`): `cost_per_outcome` → `round(spend / outcomes, 2)` USD; `max_confirmed_outcomes` → outcome count; `net_value` → `outcomes * outcome_value_usd − spend − outcomes * incentive_cost_usd` when the request gives those terms, else `null` with status `unavailable` (per-ad value terms stated only in the question text are left for the model to apply). Zero outcomes with spend → value `null`, status `unavailable`.

- [ ] **Step 1: Failing tests** (case_01, `as_of` 2026-06-05):

```python
CTX = make_ctx("case_01", sample=True)  # helper in conftest: builds CaseContext from sample_marketing_requests.csv

def test_delivery_metrics_case01_boston():
    rows = {r["delivery_id"]: r for r in delivery_rows(CTX, scope_id="scope_110")}
    assert rows["delivery_01"]["primary"] == {"name": "cost_per_outcome", "value": 6.0, "unit": "USD", "status": "confirmed"}
    assert rows["delivery_02"]["primary"]["value"] == 9.0
    assert rows["delivery_01"]["secondary"]["meets_limit"] is False

def test_delivery_metrics_hide_future_report():
    text = json.dumps(run_tool(CTX, "get_delivery_metrics", {"scope_id": "scope_29"}))
    assert "secondary-report_05" not in text and "secondary-report_04" in text

def test_list_scopes_shows_active_limit():
    out = json.loads(run_tool(CTX, "list_scopes", {})[0]["text"])
    assert any(l["limit_id"] == "ad-limit_01" and l["max_spend_usd"] == 55.0 for l in out["ad_limits"])

def test_ab_test_case01():
    out = json.loads(run_tool(CTX, "list_ab_tests", {})[0]["text"])
    assert "ab-test_01" in [c["comparison_id"] for c in out]

def test_video_segment_timestamp():
    out = json.loads(run_tool(CTX, "get_video_segments", {"delivery_id": "delivery_03"})[0]["text"])
    assert any(s["segment_report_id"] == "video-segment_02" and s["range"] == "00:03–00:04" for s in out)

def test_view_creative_image_block():
    blocks = run_tool(make_ctx("case_02", sample=True), "view_creative", {"ad_id": <an image ad of campaign_01>})
    assert any(b["type"] == "image" for b in blocks)

def test_bad_tool_args_raise():
    with pytest.raises(ToolError):
        run_tool(CTX, "get_video_segments", {"delivery_id": "delivery_999999"})
```

(Pick the image ad ID for `test_view_creative_image_block` from `ads.sqlite` when writing the test.)

- [ ] **Step 2:** Run → FAIL. **Step 3:** Implement. **Step 4:** Run → PASS. **Step 5:** Commit `feat: evidence tools`.

**Explain:** tool design (narrow, case-scoped, IDs on every number), why arithmetic lives in tools.

---

### Task 4: Agent loop, `submit_plan` and checker

**Files:**
- Create: `code/agent/prompts.py`, `code/agent/checker.py`, `code/agent/loop.py`, `code/tests/test_checker.py`, `code/tests/test_loop.py`

**Interfaces:**
- Consumes: Task 3 `TOOL_SCHEMAS`, `run_tool`, `ToolError`, `delivery_rows`.
- Produces:
  - `SYSTEM_PROMPT: str` (stable; no dates or case data; includes decision rules from the problem statement and one condensed worked sample).
  - `check_plan(ctx: CaseContext, plan: dict, retrieved_ids: set[str]) -> list[str]` — empty list means valid.
  - `async run_case(client, ctx: CaseContext, model: str, effort: str, max_turns: int = 20, max_fixes: int = 2) -> dict` returning `{"case_id", "plan": dict | None, "status": "ok" | "checker_failed" | "no_submit" | "api_error", "checker_errors": list[str], "messages": list, "usage": {"calls": int, "input_tokens": int, "output_tokens": int, "cache_read_input_tokens": int, "cache_creation_input_tokens": int}, "model": str}`.

Checker rules (each a distinct error string):
1. Allocations are integers ≥ 1 USD (worked answers use whole dollars).
2. `sum(allocations) + unallocated_budget_usd == budget_usd` (tolerance 0.01).
3. Every allocated `scope_id` belongs to this case and has `eligible = 1`.
4. Every allocated `ad_variant_id` is a `campaign` ad for this campaign.
5. Per scope: total allocation ≤ `max_spend_usd`; per scope+ad: ≤ active ad limit `max_spend_usd`.
6. Every funded ad+scope that has a visible secondary value does not fail the limit (`meets_limit` is not False) per `delivery_rows`; where the funded ad has no delivery in that scope, no error (the model must justify it in the rationale).
7. Every `evidence_refs[].source_id` is either the case_id, a scope/ad/delivery ID, or an ID present in `retrieved_ids` (IDs that appeared in tool results this case).
8. All `_json` fields are lists of objects; `decision_metrics` entries have `primary` and `secondary` with `name, value, unit, status`.

Loop: `AsyncAnthropic().messages.create(model=..., max_tokens=16000, system=SYSTEM_PROMPT, tools=TOOL_SCHEMAS, messages=..., cache_control={"type": "ephemeral"}, output_config={"effort": effort})`. First user message: the case's request fields + question. On `tool_use` blocks: run all, return all `tool_result`s in one user message; `ToolError` → `is_error: true`. On `submit_plan`: run `check_plan`; errors → `tool_result` with `is_error: true` listing them, up to `max_fixes`; then accept with status `checker_failed`. `end_turn` without submit → one nudge message, then `no_submit`. Accumulate `usage` from every response. Catch `anthropic.RateLimitError` / `APIStatusError` / `APIConnectionError` separately (SDK already retries 2×); final failure → `api_error`.

- [ ] **Step 1: Failing checker tests** (case_01, budget 180): the worked allocation (`ad_12`/`scope_110` 55, `ad_13`/`scope_29` 110, unallocated 15) → `[]`; `ad_12`/`scope_110` 60 → ad-limit error; `ad_13`/`scope_110` 70 → secondary-limit error (12% > 10%); allocations 100+110, unallocated 0 → budget error; a `scope_id` from another case → eligibility error; `evidence_refs` citing `secondary-report_05` with `retrieved_ids` from the real tools → citation error.
- [ ] **Step 2:** Failing loop test with a fake client (scripted responses: one `get_request` tool_use, then a valid `submit_plan`) → `status == "ok"`, usage summed over 2 calls; second fake script with an invalid plan then a valid one → one `is_error` tool_result sent, final `status == "ok"`.
- [ ] **Step 3:** Implement. **Step 4:** Tests pass.
- [ ] **Step 5:** Live smoke: `uv run --project code python code/main.py --sample --cases case_01 --model claude-haiku-5-5` (needs Task 5's CLI; if Task 5 isn't done, a 10-line script). Read the trace together.
- [ ] **Step 6:** Commit `feat: agent loop with plan checker`.

**Explain:** the loop line by line; why errors return to the model instead of being fixed in code; prompt caching on a growing conversation.

---

### Task 5: Run harness, traces, CSV, replay

**Files:**
- Create: `code/agent/runner.py`, `code/agent/csv_out.py`, `code/tests/test_csv_out.py`
- Modify: `code/main.py`

**Interfaces:**
- Consumes: Task 4 `run_case`.
- Produces:
  - CLI: `main.py [--sample] [--cases ID ...] [--limit N] [--model M] [--effort E] [--concurrency 8] [--replay] [--out PATH]`. Default input `dataset/marketing_requests.csv`, default out `output.csv` at repo root; `--sample` uses the sample CSV and writes `code/runs/sample_output.csv`.
  - Traces: `code/traces/<run_name>/<case_id>.json` (the `run_case` dict). Existing trace with status `ok`/`checker_failed` → skipped on rerun (resume).
  - `plan_to_row(case_id: str, plan: dict | None) -> dict` — `None` → fallback row: `[]` everywhere, `unallocated_budget_usd` = full budget, rationale states no plan was produced.
  - `write_csv(rows: list[dict], path: Path, expected_ids: list[str]) -> None` — asserts header, one row per expected ID, compact JSON (`separators=(",", ":")`, `ensure_ascii=False`), LF.
  - `--replay` rebuilds the CSV from traces with no API calls.

- [ ] **Step 1: Failing tests:** CSV round-trip with a rationale containing a comma, quote and newline and JSON with `“”` and `–` → parsed back identical, file has no `\r`; `write_csv` with a missing case ID raises; `plan_to_row(id, None)` gives `unallocated_budget_usd == budget`.
- [ ] **Step 2–4:** Implement, pass.
- [ ] **Step 5:** Run all 37 samples on Haiku. Record total tokens and cost from traces.
- [ ] **Step 6:** Commit `feat: run harness, traces, csv writer`.

---

### Task 6: Local sample score + safety-net full run (before 17:00)

**Files:**
- Create: `code/evaluation/sample_score.py`, `code/tests/test_sample_score.py`

**Interfaces:**
- Produces: `score_case(pred: dict, gold: dict) -> dict` with keys `alloc_exact` (same set of (ad, scope, amount)), `alloc_pairs` (Jaccard over (ad, scope)), `unallocated_match` (|Δ| ≤ 1), `comparison_ids` (Jaccard over analyzed comparison IDs), `refs` (Jaccard over source IDs), `checker_ok`; `main()` prints per-case and mean scores for `code/runs/sample_output.csv` vs `dataset/sample_output.csv`.

- [ ] **Step 1:** Failing test: gold row scored against itself → all 1.0 / True; against an empty plan → 0.
- [ ] **Step 2–3:** Implement, pass, run on the sample results; show the participant the weakest cases.
- [ ] **Step 4:** Cost projection = sample cost / 37 × 500. If ≤ ~$5 on Haiku, start the full run: `uv run --project code python code/main.py --model claude-haiku-5-5` (background). Verify: 500 rows, header exact, all IDs present. This is the safety-net `output.csv`.
- [ ] **Step 5:** Commit `feat: local sample scoring`.

---

### Task 7 (dinner, Claude alone): improve against samples

No new interfaces. Iterate on `SYSTEM_PROMPT`, tool outputs and descriptions using `sample_score.py`; each change is one commit with its before/after mean score. Log every decision and its reason in `docs/while-you-were-out.md`. Do not touch `visibility.py` logic without a failing test. Do not spend more than ~$3 of API budget during this phase.

---

### Task 8: Evaluator and usage report

**Files:**
- Create: `code/evaluation/checks.py`, `code/evaluation/judge.py`, `code/evaluation/usage.py`; Modify: `code/evaluation/main.py`; Test: `code/tests/test_evaluation.py`

**Interfaces:**
- Consumes: traces dir, `check_plan`, `score_case`.
- Produces:
  - `deterministic_verdict(trace: dict) -> dict` — `{"evidence": pass/fail + notes (brief, scopes and delivery metrics retrieved? any cited ID not retrieved?), "reasoning": (decision_metrics values match tool-computed values for the same delivery/scope), "decision": (checker result on the final plan)}`.
  - `async judge_case(client, trace, model) -> dict` — LLM judge on `claude-haiku-5-5`; input: request, list of tool calls with short results, final plan; output (structured JSON): verdict `pass|weak|fail` per Evidence/Reasoning/Decision + one-sentence reason. Cut first if behind schedule.
  - `write_evaluation_md(verdicts, path)` — summary table + one section per scored `case_id` (500): overall verdict, three sub-verdicts, reason, relevant steps (tool calls).
  - `write_usage_md(traces, judge_usage, path)` — providers, models, calls, input/output/cache tokens per model and total, average per request, estimated cost with the prices in Global Constraints.
- CLI: `uv run --project code python code/evaluation/main.py --traces code/traces/<run> [--no-judge]` writes `code/evaluation/evaluation.md` and `code/evaluation/usage_report.md`.

- [ ] **Step 1:** Failing tests: a trace whose plan cites an unretrieved ID → evidence fail; a trace with checker errors → decision fail; usage over two fake traces sums correctly and cost = tokens × price.
- [ ] **Step 2–4:** Implement, pass, run on the sample traces.
- [ ] **Step 5:** Commit `feat: evaluator and usage report`.

---

### Task 9: Light review, final run, packaging (21:00 → 23:15, together)

- [ ] **Step 1:** `/to-review` lightly per `CLAUDE.md` (pytest, design-doc check, `/code-review low`); fix confirmed bugs.
- [ ] **Step 2:** Participant chooses the final model from the measured numbers. Final full run into a fresh run name; verify 500 rows, exact header, all IDs, no `\r`.
- [ ] **Step 3:** Evaluator on the final traces → `evaluation.md` (500 verdicts) and `usage_report.md`.
- [ ] **Step 4:** `code/README.md`: setup (`uv sync`, `.env` with `ANTHROPIC_API_KEY`), the one command to reproduce `output.csv`, `--replay`, how comparisons are used, how the evaluator reviews decisions, cost and nondeterminism.
- [ ] **Step 5:** Copy the final traces' `<run>` into `code/traces/` (only the scored run). Stage per SUBMISSION.md into `submission-stage/` (exclude `.venv`, `.cache`, `__pycache__`, sample runs), `zip -r ../code.zip .`, unzip into a temp dir and run `--replay` from it to confirm it regenerates the identical CSV.
- [ ] **Step 6:** Export coding-agent traces per `agent_trace_instructions.md` → `agent-trace.zip`; `python3 -m zipfile -c chat_transcript.zip log.txt agent-trace.zip`; list it.
- [ ] **Step 7:** Participant submits (browser or MCP) when ready for the interview.
