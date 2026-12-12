# Campaign budget agent (HackerRank Orchestrate, December-26)

@AGENTS.md

Design: `docs/superpowers/specs/2026-12-12-campaign-agent-design.md`. The participant's goal is learning to build agents: Claude builds in small steps and explains each one before moving on.

## Skills

- **tdd-pair** applies only to the evidence-visibility logic: which outcome, secondary and video reports and which ad limits are visible at `as_of`, and whether each is confirmed, pending, partial or unavailable. Expected values come from the worked samples in `dataset/sample_output.csv`. All other code is built by Claude (design option 2).
- **to-review** runs lightly, once, before the final full run:
  - Tier 0: `uv run pytest`.
  - Tier 1: skipped (tools not installed).
  - Tier 2: spec = the design doc above, not a tracker ticket; then `/code-review low`.
  - Tier 3: skipped unless the participant asks.
- **to-refactor** isn't used; findings are fixed directly or noted in the README.

## Workflow

- Tracker: none. No GitHub issues or PRs; this checkout is a clone of the challenge repo.
- Work on branch `solution`; `to-review` diffs it against `main`.
- No PR budget; the deadline wins.
- Python via `uv` (`uv add`, `uv run`). Solution code lives in `code/`. Never edit `dataset/`.
- `output.csv` is only ever produced by running the solution; never edit it by hand.
