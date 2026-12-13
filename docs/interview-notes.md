# Interview notes: "Are the Campaigns Working?"

Read this before the interview. Every number here comes from the submitted run (`scored-haiku-v5`) or the logged development runs.

## The 30-second version

I built a tool-using Claude agent. For each of the 500 marketing requests, it decides which ads to fund, where, and how much, without breaking the client's budget, spend caps or secondary-metric limit, using only evidence available by the request's `as_of` date.

- **Tools do the math.** Claude calls ten tools that read the SQLite data, already filtered to the cutoff, with every metric pre-computed and every number tagged with its source record ID.
- **A checker enforces the rules.** It checks budget, eligibility, caps, ad limits, the secondary limit and citations, and sends errors back to Claude to fix.
- **An evaluator grades every case.** It uses automated checks plus an AI judge that I calibrated against the official answers first.

Results: 500/500 plans pass the checker. The evaluation gives 478 pass, 22 weak, 0 fail. On the sample cases it matches 36/36 official allocations exactly. Cost: $2.63 for the run plus the evaluation, about half a cent per request, on Claude Haiku 5.5.

## Architecture (one line each)

| Part | File | What it does |
|---|---|---|
| Data access | `code/agent/data.py` | Read-only SQLite; `CaseContext` (case, campaign, cutoff) is frozen and given to tools by the loop, not the model |
| Cutoff rules | `code/agent/visibility.py` | What was known at `as_of`: visible, pending, unavailable, active ad limits (written test-first with `tdd-pair`) |
| Tools | `code/agent/tools.py` | `get_brief`, `list_scopes`, `get_delivery_metrics`, `list_ab_tests`, `get_video_segments`, `view_creative`, `get_peer_ads`, `estimate_test_cost`, `get_request`, `submit_plan` |
| Loop | `code/agent/loop.py` | Hand-written tool-use loop: call Claude → run the tools it asked for → return results → repeat until `submit_plan` |
| Checker | `code/agent/checker.py` | Validates the plan; errors go back as a tool error; up to 2 fixes |
| Prompt | `code/agent/prompts.py` | Decision rules plus one worked sample as a format example; cached |
| Runner | `code/agent/runner.py`, `code/main.py` | 8 cases in parallel, one trace per case, resume, `--replay` |
| Evaluator | `code/evaluation/` | Automated checks + calibrated AI judge → `evaluation.md`, `usage_report.md` |

### Architecture diagram

```mermaid
flowchart LR
    CSV[("dataset/<br/>marketing_requests.csv")] --> Main["main.py"]
    Main --> Runner["runner.py<br/>8 cases in parallel, resume"]
    Runner -->|"one CaseContext<br/>(case, campaign, as_of)"| Loop["loop.py<br/>tool-use loop"]
    Loop <-->|"system prompt (cached)<br/>+ tool schemas"| Claude(["Claude Haiku 5.5"])
    Loop --> Tools["tools.py<br/>10 tools, math in Python"]
    Tools --> Vis["visibility.py<br/>as_of cutoff rules"]
    Tools --> Data["data.py<br/>read-only SQLite"]
    Tools --> Media["media.py<br/>images, ffmpeg frames"]
    Data --> DB[("dataset/ SQLite")]
    Loop -->|"submit_plan"| Checker["checker.py<br/>budget, caps, limits, citations"]
    Checker -->|"errors (up to 2 fixes)"| Loop
    Runner --> Traces[("code/traces/<br/>one JSON per case")]
    Traces -->|"csv_out.py"| Out[("output.csv")]
    Traces --> Eval["code/evaluation/<br/>checks + calibrated judge"]
    Eval --> Reports[("evaluation.md<br/>usage_report.md")]
```

### Sequence for one case

```mermaid
sequenceDiagram
    participant R as runner.py
    participant L as loop.py
    participant C as Claude Haiku 5.5
    participant T as tools.py
    participant K as checker.py

    R->>L: run_case(CaseContext)
    L->>C: first message + system prompt + tool schemas
    loop until submit_plan passes (max 20 turns)
        C-->>L: tool_use (e.g. get_brief, list_scopes, get_delivery_metrics)
        L->>T: run_tool(ctx, name, args)
        Note over T: only records with reported_on <= as_of
        T-->>L: results tagged with record IDs
        L->>L: remember retrieved IDs
        L->>C: tool_result
    end
    C-->>L: submit_plan(plan)
    L->>K: check_plan(ctx, plan, retrieved IDs)
    alt errors and fixes < 2
        K-->>L: error list
        L->>C: tool_result (is_error) "Plan rejected. Fix these..."
        C-->>L: submit_plan(fixed plan)
        L->>K: check_plan again
    end
    K-->>L: no errors
    L-->>R: plan, status, tool calls, usage
    R->>R: save trace JSON, add cost
```

If Claude replies without calling a tool, the loop nudges it once to call `submit_plan`. Any tool failure goes back as an error message, and any crash in a case is caught in the runner so the other cases keep going.

What the agent actually did on the 500: every case called `get_brief`, `list_scopes` and `get_delivery_metrics`; 495 looked up A/B tests; 328 inspected creatives (images or video frames); 51 read video segment metrics; 22 used `estimate_test_cost`. **172 cases (34%) had a plan rejected by the checker and fixed it.** That's the feedback loop doing real work.

## Key decisions and why

1. **A real agent, not a pipeline.** I considered three designs: code gathers everything and makes one LLM call; a tool-using agent; or several agents. A pipeline is cheaper but the model never chooses what to look at, and the challenge asks for tools and for grading "what evidence it retrieved". Multi-agent was too much plumbing for 24 hours.
2. **Tools do all arithmetic; the model reasons.** LLMs make arithmetic slips. Cost per outcome, net value, pooled A/B arms and rates are computed in Python, and the model copies them.
3. **The cutoff is enforced in code.** The tools only ever return records with `reported_on <= as_of`. The model can't accidentally use a report published after the decision date, because it never sees one.
4. **The checker rejects but never edits.** Errors go back to Claude so the plan stays the agent's own decision. The challenge also forbids patching outputs. The only "repair" is decoding JSON-wrapping slips (an array sent as a string); the content is never changed.
5. **Citations must come from tools.** A plan can only cite record IDs a tool actually returned in that case. That blocks fabricated or future-dated sources.
6. **Haiku 5.5, not a bigger model.** Haiku costs $0.10 / $0.50 per million tokens and Sonnet 5.5 costs $2 / $10. A Sonnet run of 500 cases would have exceeded my $20 budget, and Haiku already matched 36/36 official sample allocations.
7. **Prompt rules came from failures, then were measured.** The first sample run matched 31/36 allocations. The 5 misses showed three general habits: stopping at past spend, leaving a placement's leftover room empty, and treating what-if questions as reasons not to book. Rules for those took it to 36/36, and it stayed there across later runs.

## The evaluator, and the judge calibration story (likely question)

- **Automated checks per case.** *Evidence*: right tools called, and every cited source actually retrieved. *Reasoning*: every metric in the plan matches the tool-computed value, single or pooled across deliveries, and nothing pending is called confirmed; comparisons use recorded test and arm IDs. *Decision*: the plan checker.
- **AI judge.** It reads the request, the evidence, the check notes and the plan, then grades three areas: pass, weak or fail.
- **Calibration.** Before trusting the judge, I had it grade the **37 official worked answers**. The first version failed most of them. It was grading how much each plan *explained*, not whether it was *right*. I rewrote the rubric so that fail means a wrong number, a broken rule, a worse choice or a contradicted claim. Then **Haiku (high effort) passed 35/37 official answers with no area failing, and Sonnet passed only 22/37** at ten times the cost. Lesson: *test your judge on known-good answers before trusting it.* Even after calibration the judge calls brief answers "weak", so "weak" is advice only and a judge "fail" lowers the verdict.
- **The evaluator's own bugs.** The first full evaluation flagged 76 cases. About 75% were bugs in *my check*: it ignored value terms the agent passed to the tool, didn't handle numbers pooled across deliveries, and compared forecasts with history. The rest were real agent format mistakes (annotated arm labels, fake "analyzed" tests). I fixed the check and the prompt, and the full evaluation dropped to 0 fails.

## Things that went wrong (and what I did)

- **A crash mid-run.** One video's audio was 16 ms longer than its picture. Asking ffmpeg for the last frame returned nothing, and an uncaught error stopped the run at case 98. Fixes: step back from the end of the video; turn any tool failure into an error message for the model; one broken case can't stop the others. I tested every video in the dataset (92/92).
- **Malformed JSON from the model.** Sometimes it sent an array as a string, or let the rest of the plan spill into that string. I added a decoder that recovers the content, reran the 5 affected cases, and rebuilt the CSV from the traces. This is documented in the README.
- **An unfair test I caught myself.** My first live test matched the worked answer exactly, but that case's answer was the format example in the prompt. I excluded it from all local scoring.
- **Log timestamps.** The early log entries had estimated times. I added a correction note and used the real clock from then on.

## Tried and not adopted

- **A checker rule that quoted copy must be in the ad.** It passed the official answers, but on the real run it would have rejected correct plans that quote text *printed in images or video frames*, which the code can't read. Principle: **enforce in code only what code can verify exactly.**
- **Prompt rules for creative grounding, runnable test proposals and checked rankings (v6).** The judge graded them no better than v5 on the samples; the difference was within noise. A fair test on the flagged scored cases needs a control group, because rerunning only flagged cases makes any change look good (regression to the mean). I chose to keep v5.

## Numbers to remember

| | |
|---|---|
| Requests | 500 scored, 37 samples |
| Checker pass | 500/500 |
| Evaluation | 478 pass, 22 weak, 0 fail |
| Sample allocations vs official answers | 36/36 exact (case_01 excluded) |
| Sample citation overlap | ~55–66% (varies run to run) |
| Cost | $2.63 run + evaluation; $0.0053 and ~38.7k tokens per request; ~2.7 agent API calls per case |
| Total development API spend | about $12 |
| Tests | 74 |

## Likely questions, short answers

- **How do you stop the agent using future data?** The tools filter by `as_of` in code, and the cutoff comes from the frozen case context the loop passes in, not from the model. Citations are checked against what the tools returned.
- **How do you use A/B comparisons?** `list_ab_tests` gives completed tests with what changed and what was held fixed, with pooled results per arm. A specific element gets credit only if the test isolated it; otherwise the full ads are compared. Both arms are reported on the primary and secondary metrics. When more evidence would change the plan, the agent proposes a test with arms, what's held fixed and a decision rule, plus cost and timing when the request gives prices.
- **Why is it not "just deterministic code"?** The model reads the free-text question (the traps live there), decides which evidence to gather, looks at images and video frames, ranks options, and writes the comparisons, creative recommendations and rationale. Code supplies correct numbers and enforces hard rules.
- **What would you do with more time or budget?** A controlled A/B of the v6 prompt on the scored cases the judge flagged; self-consistency (run each case 3 times and take the majority plan); raise citation completeness; try Sonnet on the hardest cases only.
- **How did you use AI to build it?** Claude Code built it in explained steps. I made the design calls (architecture B, the $20 budget, which fixes to pursue, judge calibration, keeping v5). For the cutoff logic we used my `tdd-pair` skill: Claude wrote the failing tests and step-by-step guidance, and at my request implemented it. Every decision is in `log.txt` and the design and plan docs.
- **Nondeterminism?** Allocations were stable (36/36 in three consecutive sample runs, v3 to v5); citations vary (55–66%). `--replay` reproduces the submitted CSV byte-for-byte from the packaged traces.
