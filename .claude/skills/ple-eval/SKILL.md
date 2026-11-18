---
name: ple-eval
description: Test and evaluate the PLE agent harness. Use after any change to harness.py, serve.py, submission.yaml or requirements.txt, and whenever asked to run, test, score, compare, debug or log a harness run, an ablation or a dev-set result.
---

# ple-eval: the harness feedback loop

Pick the **cheapest tier that can answer the question**. Never report an improvement that a higher tier hasn't confirmed.

| Tier | Command | Needs | Answers |
|---|---|---|---|
| 0 | `scripts/test.sh` | nothing | Does the loop logic still hold? (tools, wrap-up, retries, context cuts, nudges, entry invariants) |
| 1 | `uv run python -m kit check ../ple-agent-harness --env-file local.env` (from `../ple-bench`) | Docker + model | Does it build, bind `$PORT` in 120 s, and pass the smoke and MCP tasks? |
| 2 | `uv run python eval/run.py ../ple-agent-harness --env-file local.env --no-export --tasks <ids>` | model (+ judge for rubric tasks) | Real score, tokens and time on a small subset |
| 3 | same, no `--tasks` (and no `--no-export` for the final run) | model + judge, hours | Full dev numbers for the Writeup; writes `artifacts/` |

## Rules
1. **Every harness edit:** run Tier 0. If you changed behaviour, add or adjust a test in `tests/test_harness.py` in the same change (scripted `FakeModel` + `FakeSession` in `tests/fakes.py`). A failing Tier 0 blocks everything else.
2. **Packaging changes** (`submission.yaml`, `requirements.txt`, `serve.py`, new deps or binaries): also run Tier 1.
3. **Claiming an improvement:** run Tier 2 on the same task subset as the baseline, then `scripts/summarize_run.py <run> --compare <baseline-run>`. A single LLM-judged run varies by a few points, so for `rubric`/`checks-judge` tasks, trust only deltas that repeat across ≥2 runs or show up on several tasks.
4. **Log every Tier 2/3 run** that tests a hypothesis: `scripts/summarize_run.py <run> --log "<what changed>" [--note "..."] [--price-in X --price-out Y --price-cache Z]`. That appends a row to the results log in `docs/PLAN.md`, which feeds the Writeup ablation table and the score-vs-cost plot. Record failed ideas too; they score under rubric 1.
5. **Spend:** before any Tier 2/3 run, state the task count and the expected cost and time from earlier rows. Ask the user before a full dev run (Tier 3) or anything over about 5 tasks.
6. **Never** special-case task ids or hard-code outputs (a Tier 0 test guards ids). Never put keys in this repo; they live in `../ple-bench/local.env`.
7. An ablation that changes architecture or model choice gets an ADR in `docs/adr/`.

## Default Tier 2 subsets
- **Fast, script-graded, no judge, no world images:** `wind-diaphragm-shear,seismic-diaphragm-shear,roof-deck-design,mv-conveyance-study`
- **Judge-graded sample:** `footing-settlement-verification,engineers-estimate-check,lv-cable-sizing`
- **Hard geometry (IFC):** `data-center-site-model,data-hall-mep-routing`

Keep a subset fixed across a series of ablations so the deltas are comparable.

## Reading a run (`../ple-bench/runs/<run>/`)
- `results.json`: scores, status/kind, seconds, tokens. Summarise it with `scripts/summarize_run.py`.
- `attempt1/jobs/dev/<task>__<id>/`:
  - `agent/<name>.txt`: protocol transcript. Read this first to see what the agent actually did.
  - `agent/serve.log`: harness logs (tool calls, retries, "context full" cuts).
  - `verifier/`: `grade.json`, `test-stdout.txt` (which checks failed and why), or `GRADER_FAILED.txt`.
- `harbor view runs/<run>/attempt1/jobs` browses trials.

**Failure triage:** tag each failed task with one primary cause and add it to the PLAN notes. These tags become Writeup figure 3.
- `misread-input`: drawing, PDF or CAD callout misread
- `wrong-code-clause`: wrong standard or table
- `unit-error`
- `stopped-early`: ended before deliverables were complete
- `wrong-path-or-format`: deliverable missing or misnamed
- `tool-failure`: MCP, timeout or crash
- `context-loss`
- `reasoning`: wrong method

## Cheaper re-checks (no harness run)
- Judge grading failed: `eval/run.py --regrade runs/<run> --env-file local.env`
- Re-score committed artifacts offline: `eval/run.py --artifacts ../ple-agent-harness`
- Live debugging: `kit up ../ple-agent-harness` (prints `ws://`), then `eval/run.py --url ws://127.0.0.1:<port> --name ple-agent-harness --tasks <id>`. Don't submit artifacts from `--url` runs.

## Laptop limits
18 CPU / 29 GB / no GPU: about 1 large task (6 CPU, 16.25 GB slot) at a time. World-task images are about 17 GB each, and disk is about 80% full, so check `df -h ~` before rubric/world runs. Each task can run up to 6 h, so start long runs in the background.
