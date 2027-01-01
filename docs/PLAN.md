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
| 2026-12-04 | baseline (`minimal`), 30-min call timeout | MiniMax-M3.1-Flash (local only) | wind-diaphragm-shear | none (cancelled) | 187 steps, 39.3M in (38.9M cached), 290k out, about $0.82 | Killed by a 2-h wrapper timeout on the run command (task limit is 6 h); all 5 deliverables were written but the trial can't be regraded. One call stalled silently for 30 min. Context about 210k tokens per call by the end. |
| 2026-12-04 | same, meant to use a 60-s call timeout | MiniMax-M3.1-Flash (local only) | wind-diaphragm-shear | **0.0** | 51 requests, 53 steps, 3 h 05 min; 2.73M in (2.19M cached), 280k out, about $0.28 | The timeout never applied: `--env-file` values don't reach the serve container (only model variables and `submission.yaml` `env:` do), so 5 calls hung 30 min each (about 2.5 h idle). The model then replied without a tool call ("Now I'll build the core DIAPH-MT solver..."), which the harness takes as the final answer: no deliverables. Run 1 also ended on such a reply. |
| 2026-12-04 | + confirm-before-finishing nudge, 300-s call timeout, 1 SDK retry | MiniMax-M3.1-Flash (local only) | wind-diaphragm-shear | **0.251** | 136 requests, 1 h 50 min; 30.1M in (29.6M cached), 282k out, about $0.68 | First real score. Rule 0.4·p + 0.6·[all feasible]·O': p ≈ 0.63, but the design was not feasible everywhere (`feasible_all=False`, min h 0.59), so the optimisation term counted 0. 2 call timeouts, both recovered. The model confirmed it was finished when asked. |
| 2026-12-27 | + one-time self-review before finishing | openai-compatible/MiniMax-M3.1-Flash | wind-diaphragm-shear | 0.260 | 107.94M in / 475k out / $1.93 | run `selfreview-20261227`; judge MiniMax-M3.1-Flash; Self-review ran (90 of 305 commands). Register families 24 -> 27 of 36, wrong register rows 9 -> 2, p 0.627 -> 0.651, but still not feasible in any scenario, so the 0.6 part pays 0. The review converted results to the required 0.6W basis, yet missed: embed counts one short per panel (ceil(L/8) instead of +1 for both ends), line loads written in kip/ft under a plf header, drifts about 10x too small (probably ft, not in). Its own checker reported 127 passed, 0 failed: it reused the author's interpretation. Cost uses prices back-solved from earlier rows. One run each, so +0.010 is within noise. |
| 2026-12-27 | Self-review v2 + MCP support, on Gemini 3.8 Flash | google-cloud/gemini-3.8-flash | wind-diaphragm-shear | 0.213 | 30.83M in / 342k out / $4.14 | run `flash-20261227`; judge claude-opus-5-5; Model changed too, so not a clean ablation. Embed count, line-load and drift units now right (review fixed the embed count). New failures: reported shears (F9) and wall reactions (F10) disagree with the re-analysis; one overturning check short by 1. Register 22 of 36 families |
| 2026-12-27 | INCOMPLETE: self-review v2 + MCP support, on MiniMax | openai-compatible/MiniMax-M3.1-Flash | wind-diaphragm-shear | 0.257 | 51.05M in / 370k out / $1.00 | run `minimax-v2-20261227`; judge MiniMax-M3.1-Flash; Do not use for comparison: the MiniMax balance ran out (HTTP 402) after 93 min, before the self-review started. The runner still marks it ok and scored the first draft. Prices back-solved from earlier rows |
| 2026-12-31 | same harness, five more script-graded tasks | google-cloud/gemini-3.8-flash | 5 tasks | 0.251 | 183.83M in / 1.71M out / $25.26 | run `flash5-20261231`; judge claude-opus-5-5; roof-deck 0.295, seismic 0.282, cooling-water 0.247, mv-conveyance 0.241, data-hall 0.191. No image tool: the model tried to read scans and drawings with its own OCR code. Seismic design was feasible in every case, but 4 must-pass checks failed because their requirements were not in the register. Costs assume the intro price |
| 2027-01-01 | + requirement sweep before the review (branch `requirement-sweep`, e5def9b) | google-cloud/gemini-3.8-flash | seismic-diaphragm-shear | 0.235 | 29.14M in / 280k out / $3.87 | run `sweep-20261231`; judge claude-opus-5-5; 0.235 vs 0.282 without it, one run each. The sweep covered 37 of 37 documents with no unresolved lines, but must-pass register recall did not rise (0.70 -> 0.67), so code-checked coverage of documents did not find the missing requirements. As-built dimensions were merged into one row without values, and capacities taken from vendor tables were not recorded. This design also failed base-anchor uplift in at least one case. Not merged |
| 2027-01-01 | + `view_image` (branch `view-image`, 07582e7) | google-cloud/gemini-3.8-flash | cooling-water-flush-plan | 0.292 | 21.61M in / 325k out / $6.61 | run `viewimage-20270101`; judge claude-opus-5-5; 0.292 vs 0.247 without it, one run each. Tokens 21.9M vs 47.4M, time 59 vs 124 min, cost $6.61 vs $15.10 for the old run at the same standard price (from 01-01). 7 views: both versions of the discharge permit, SW-02 and one pressure chart. Must-pass gate still 0. Not merged: the other five artifacts were made without it and a full re-run was ruled out |
| 2027-01-01 | + `view_image`, the other five tasks (07582e7) | google-cloud/gemini-3.8-flash | 5 tasks | 0.238 | 167.70M in / 1.50M out / $45.88 | run `viewimage5-20270101`; judge claude-opus-5-5; data-hall 0.226 vs 0.191, mv-conveyance 0.261 vs 0.241, roof-deck 0.257 vs 0.295, seismic 0.247 vs 0.282, wind 0.198 vs 0.213. With cooling-water, all six average 0.247 vs 0.245, so no score change beyond noise (mv-conveyance gained 0.020 with 0 views). 428 vs 543 min, 191M vs 217M tokens. Views: data-hall 110, wind 19, cooling-water 7, seismic 4, roof-deck 2, mv-conveyance 0. Gate 0 in every task. MERGED, with all six artifacts replaced, including the three that scored lower. Cost at the standard price |
