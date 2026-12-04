# Plan

**Deadline:** 2027-01-05 23:59 UTC (Kaggle Writeup + public GitHub commit).
**Go/no-go:** decided at the weekly review on 2026-11-22. Nothing below is committed time until then.

## Goal

Get into the Stage 2 top 100 with a well-argued Writeup, and land on the score-cost Pareto frontier with mean test score ≥ 0.138 (the prize floor). The secondary goal is learning: real long-horizon agent engineering with measured ablations.

## Milestones (if go)

| # | Target date | Milestone | Done when |
|---|---|---|---|
| M0 | 2026-11-23 | Environment works | HF dataset access, a model endpoint chosen, `kit check` passes on the `minimal` baseline |
| M1 | 2026-11-30 | Baseline numbers | Baseline scored on ~5 `checks` tasks, with wall-time and token cost per task recorded |
| M2 | 2026-12-14 | First real improvements | ≥2 ablations logged (e.g. plan/verify loop, MCP tools, context compaction, self-check) |
| M3 | 2026-12-21 | Full dev run, 2 models | All 29 dev tasks on the target model plus 1 other family; failure breakdown tagged |
| M4 | 2026-12-28 | Figures + draft Writeup | Architecture diagram, score-vs-cost plot, failure breakdown; draft ≤2,000 words |
| M5 | 2027-01-03 | Submit | Final `artifacts/` committed, `kit check` says `ready to submit`, repo public/app installed, Writeup submitted (with 2 days of buffer) |

## Submission checklist

**Repo (at the submitted commit)**
- [ ] `submission.yaml` with `model_api: google-cloud/<id>` (the final target model)
- [ ] `serve.py`, `harness.py`, Apache-2.0 `LICENSE`
- [ ] `artifacts/` from `eval/run.py`: unpacked, ≤512 MiB, ≤10k files, no LFS, no symlinks
- [ ] `uv run python -m kit check` and `uv run python -m kit artifacts` both pass
- [ ] Repo public at close (or the `ple-submission` GitHub App installed while private)

**Writeup (≤2,000 words)**
- [ ] 40-char commit SHA at the top; repo URL under Project Links; Media Gallery cover image
- [ ] Fig 1: architecture diagram
- [ ] Fig 2: dev score vs compute (calls/tokens/runtime), with the plateau marked
- [ ] Fig 3: failure breakdown on the 29 dev tasks
- [ ] Rubric 1 (25): insight + failure analysis, with ablations ("added X: A→B") and ideas that failed
- [ ] Rubric 2 (25): one dev-task trajectory compared with a licensed engineer's workflow
- [ ] Rubric 3 (15): ≥2 models (ideally different families) with a comparison table of accuracy and token cost
- [ ] Rubric 4 (20): efficiency and scaling, plus a headroom estimate
- [ ] Rubric 5 (15): readable for an ML researcher; headline finding at the top
- [ ] The judge model used for dev scores, stated if it was not Claude Opus 5.5

## Open questions
- **Model access:** Vertex AI on my own GCP project (sponsored models, billed to me) or personal API keys (local-only entries)? This decides cost per iteration.
- **Artifacts model:** the PLE sample README says to generate `artifacts/` with the exact `model_api` you submit. The Kaggle rules allow generating on another model and switching, as long as it is documented. Safest: make the final artifacts run on the target `google-cloud/*` model.
- **Target model:** pick by score per dollar (Pareto), not just score. Gemini 3.8 Flash is the cheap baseline; Opus 5.5 and Gemini 4 Argon are the strong candidates.
- **Budget:** cap API spend per week once M1 cost numbers exist.

## Results log

| Date | Change | Model | Tasks | Score | Tokens / cost | Notes |
|---|---|---|---|---|---|---|
| — | baseline (`minimal`) | — | — | — | — | not run yet |
| 2026-12-04 | baseline (`minimal`), 30-min call timeout | MiniMax-M3.1-Flash (local only) | wind-diaphragm-shear | none (cancelled) | 187 steps, 39.3M in (38.9M cached), 290k out, about $0.82 | Killed by a 2-h wrapper timeout on the run command (task limit is 6 h); all 5 deliverables were written but the trial can't be regraded. One call stalled silently for 30 min. Context about 210k tokens per call by the end. |
