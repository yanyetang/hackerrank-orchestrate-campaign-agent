# Enterprise Agent #1: Marketing budget agent

A tool-using Claude agent that tells a marketing agency where to spend its clients' remaining campaign budgets. For each of 500 requests across 30 client campaigns, it decides which ads to fund, where to run them and how much to spend, using only the evidence available at the request's decision date (`as_of`). It respects each client's budget, spend caps and secondary-metric limit, and cites the record behind every number. An evaluator then grades every decision.

I built it for the [HackerRank Orchestrate December 2026](https://github.com/interviewstreet/hackerrank-orchestrate-december26) challenge, "Are the Campaigns Working?".

**Results:** all 500 plans pass the rule checker; the evaluator gives 478 pass, 22 weak and 0 fail. On the 37 sample requests the agent matches 36 of the 36 official allocations exactly. A full run on Claude Haiku 5.5 costs about $2.63, including evaluation.

## How it works

- **Tools do the math.** Claude calls ten tools that read the SQLite data, already filtered to the `as_of` cutoff. Every metric is pre-computed and tagged with the ID of its source record.
- **A checker enforces the rules.** It verifies budget, eligibility, caps, ad limits, the secondary limit and citations, and sends any errors back to Claude to fix.
- **An evaluator grades every case.** It combines automated checks with an AI judge that was calibrated against the official worked answers first.

## Where to look

| Path | Contents |
| --- | --- |
| [`code/`](./code) | The agent, tools, checker and evaluator. [`code/README.md`](./code/README.md) covers setup, the one-command run, how comparisons are used, and reproducibility. |
| [`code/evaluation/`](./code/evaluation) | Per-case verdicts (`evaluation.md`), the token and cost report (`usage_report.md`), and judge calibration |
| [`docs/`](./docs) | The design spec, the implementation plan, and a [project overview](./docs/project-overview.md) with architecture and sequence diagrams |
| [`problem_statement.md`](./problem_statement.md) | The original task and output contract |
| [`dataset/`](./dataset) | The challenge data (synthetic figures) |

## Quick start

```bash
cd code && uv sync && cd ..
echo "ANTHROPIC_API_KEY=sk-ant-..." > .env
uv run --project code python code/main.py --sample   # 37 sample requests
uv run --project code python code/main.py            # 500 requests -> output.csv
```

Requires Python 3.14+, [uv](https://docs.astral.sh/uv/), and `ffmpeg`. Details are in [`code/README.md`](./code/README.md).

## Dataset

Each request is a separate client decision. `case_id` finds the evidence for a request, and `campaign_id` finds the shared brief.

| File or folder | Contents |
| --- | --- |
| [`marketing_requests.csv`](./dataset/marketing_requests.csv) | 500 scored requests with decision dates, budgets, and metric rules |
| [`sample_marketing_requests.csv`](./dataset/sample_marketing_requests.csv) | 37 sample requests |
| [`sample_output.csv`](./dataset/sample_output.csv) | 37 worked plans matched to the sample requests by `case_id` |
| [`campaign_briefs/`](./dataset/campaign_briefs/) | Goals, target audiences, success criteria, budgets, and deadlines for 30 campaigns |
| [`ads.sqlite`](./dataset/ads.sqlite) | Client and competitor ad copy, call-to-action labels, and media paths |
| [`media/`](./dataset/media/) | Creative assets referenced in the ad catalog |
| [`case_scopes.sqlite`](./dataset/case_scopes.sqlite) | Markets, audiences, placements, eligibility, and scope caps |
| [`delivery_report.sqlite`](./dataset/delivery_report.sqlite) | Ads that ran, delivery dates, impressions, engagement, and spend |
| [`outcome_reports.sqlite`](./dataset/outcome_reports.sqlite) | Funnel counts and qualifying outcomes by reporting date |
| [`secondary_reports.sqlite`](./dataset/secondary_reports.sqlite) | Secondary metric counts, denominators, and observation windows |
| [`ad_limits.sqlite`](./dataset/ad_limits.sqlite) | Ad-specific spending and fulfillment limits |
| [`ab_tests.sqlite`](./dataset/ab_tests.sqlite) | Completed A/B comparisons and the deliveries assigned to each arm |
| [`video_segment_metrics.sqlite`](./dataset/video_segment_metrics.sqlite) | Playback and CTA engagement by timestamp range for selected videos |
| [`output.csv`](./dataset/output.csv) | Blank submission template |

## License

The MIT [LICENSE](./LICENSE) covers my files: `code/` and `docs/`. The challenge statement and `dataset/` come from [interviewstreet/hackerrank-orchestrate-december26](https://github.com/interviewstreet/hackerrank-orchestrate-december26) and belong to HackerRank.
