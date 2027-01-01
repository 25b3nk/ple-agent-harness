# The gate never opened: an agent that does the engineering but loses the paperwork

**Commit:** `[40-CHARACTER SHA]` · **Model:** `google-cloud/gemini-3.8-flash` · **Dev tasks run:** 6 of 29

## Headline finding

On six dev tasks my harness scored 0.19 to 0.30, and every score came from the same place. PLE scores these tasks as `0.4 p + 0.6 G O'`: `p` is the share of checks passed, `O'` is design quality, and `G` is 1 only if every must-pass check is met. **`G` was 0 in all six tasks, so 60% of the marks was never in play.**

The surprise was why. In `seismic-diaphragm-shear` the grader found the design feasible in all seven load scenarios it tested. It still earned nothing for design, because four must-pass checks were voided: the agent had satisfied those requirements but never wrote them in the constraint register that the task asks for. The engineering was good enough; the record of it was not.

Two attempts to fix this with more checking gained at most 0.01. What I learned is mostly about why checking failed.

## The harness

![Figure 1: architecture](fig1-architecture.png)

It is a small loop around one model with three tools: run a command, read a file, write a file. A fourth tool appears when a task brings its own tool server. Three choices matter:

1. **Confirm before finishing.** A reply without a tool call normally ends a run. The harness first asks whether the task is really finished.
2. **Review in a fresh conversation.** When the model says it is done, a new conversation starts with only the task and the final summary. It is told that the summary is a claim, not evidence, and must find and fix errors.
3. **Survive long runs.** Failed calls are retried, old tool results are trimmed when the context is full, and the model is asked to wrap up four minutes before the limit.

Nothing in the harness depends on a task's name or a grader's checks.

## What I tried, and what happened

Each row is one run, so differences of a few hundredths may be noise.

| Change | Task and model | Score |
|---|---|---|
| Baseline loop | wind, MiniMax-M3.1-Flash | 0.000 |
| + confirm before finishing, shorter call timeout | wind, MiniMax | 0.000 → **0.251** |
| + self-review in the same conversation | wind, MiniMax | 0.251 → 0.260 |
| + requirement sweep (not merged) | seismic, Gemini | 0.282 → **0.235** |
| + `view_image` (not merged) | cooling water, Gemini | 0.247 → **0.292** |

**Asking "are you finished?" was the only clear win.** MiniMax sometimes announced its next step in plain text ("Now I'll build the solver") and stopped, leaving no deliverables. One question fixed it.

**The first self-review agreed with itself.** It raised correct register entries, but its own checker reported 127 passes and 0 failures on a design that failed in every scenario. It had reused the author's reading of the documents: one embed too few per panel, and line loads in kip/ft under a plf heading. I moved the review to a fresh conversation and told it to check units and recount from the rule's wording. Both errors were gone in the next run, although that run also changed model, so it is not a clean comparison.

**The requirement sweep covered everything and found nothing.** After the seismic result, I added a step that reads the documents one by one and lists every requirement. Code then sends the model back if a document was skipped or an item is unresolved. It reported 37 of 37 documents covered with nothing open. Must-pass requirements credited went from 70% to 67%, and the same four checks failed again. Three as-built opening sizes had been merged into one row with no dimensions, and capacities read from vendor tables were never listed. This run's design was also weaker: wall base anchors reached 37.1 kip of uplift against a 33.0 kip limit in the first scenario. I did not merge it.

The lesson: **code can prove that an agent opened every document, but not that it noticed what was in it.**

**Letting the model see was the most promising change.** Seven PDFs in `cooling-water-flush-plan` are pure scans. Without an image tool, the model spent effort on writing its own code to read them. With `view_image` it looked at images seven times, at the discharge permits, the water lab report and one pressure chart. The score rose from 0.247 to 0.292, tokens fell from 47M to 22M, and the time fell from 124 to 59 minutes. At the same price that is $6.61 instead of $15.10. The gate stayed shut, and one run cannot separate this from luck. It is not in the submitted harness, because the artifacts must come from the harness I submit and I did not have the budget to re-run all six tasks.

## Where the marks went

![Figure 3: failure breakdown](fig3-failures.png)

Four graders report enough detail to sort the failures:

- **Unrecorded requirements** appear in all four. In `mv-conveyance-study`, 29 of 39 must-pass requirements were missing from the register.
- **Wrong numbers** also appear in all four, and in three of them they broke a must-pass check. In `roof-deck-design`, one zone was reported at 675 plf and re-derived at 993 plf, which left three panels overloaded.
- **Format errors** were minor, such as a missing label on a drawing.

The other two graders return almost no detail, so I leave them unsorted.

## One run beside an engineer's workflow

I am a software engineer, not a licensed structural engineer. The right-hand side is my understanding of ordinary practice and has not been reviewed by a licensed engineer. The run is `seismic-diaphragm-shear`, 197 steps in 110 minutes.

| Stage | The agent | An engineer |
|---|---|---|
| Read | Extracts text from the project PDFs, drawings and schedules, then searches the standards by keyword | Reads the governing documents first and marks them up |
| Requirements | Lists 41 requirements in one command at step 90, **after** the design is done | Starts the design criteria **before** the design, and updates them |
| Analyse | Writes its own finite-element solver for the roof and walls | Uses established software, with a hand check |
| Design | Tries deck patterns against capacity and cost | Similar, with more weight on buildability |
| Check | A fresh conversation re-reads the sources and tests the files | A second engineer recalculates key values independently |

Two differences explain most of the lost marks.

**The register was written from memory.** By step 90 the agent had satisfied rules it no longer thought of as rules. An engineer who logs a requirement on first reading does not face this problem.

**The final check compared the agent with itself.** Near the end it printed "ALL VERIFICATION CHECKS PASSED SUCCESSFULLY". That script confirmed that the spreadsheet and the JSON file agreed. They did: both gave a diaphragm load of 1,105 plf, where the grader accepts 802 or 1,244. An independent check must start from the source documents, not from a second copy of the answer.

## Two models

`wind-diaphragm-shear` is graded by script, so the judge model does not affect these scores.

| | MiniMax-M3.1-Flash | Gemini 3.8 Flash |
|---|---|---|
| Score | 0.260 | 0.213 |
| Input tokens (cached) | 107.9M (99.8%) | 30.8M (97%) |
| Output tokens | 475k | 342k |
| Time | 129 min | 55 min |
| Cost | about $1.93 | about $4.14 |
| Must-pass requirements credited | 85% | 76% |
| Main errors | Embed count, units | Reported shears and wall reactions |

MiniMax used the earlier self-review, so this compares two systems, not just two models. The failures still differ in kind: MiniMax slipped on counts and units, while Gemini's reported forces disagreed with the grader's re-analysis. Neither opened the gate.

## Efficiency and headroom

![Figure 2: score against compute](fig2-score-vs-compute.png)

**More compute did not help, but better input might.** On the wind task, 3.6 times the tokens bought 0.01. Across the six Gemini tasks, the most token-hungry run (`data-hall-device-takeoff`, 68M) scored lowest. The one change that raised a score while cutting tokens was `view_image`.

**Most tokens are repeats.** The six Gemini runs used 214.7M input tokens, 96% of them cached, because every call resends the history. In the run I measured, the average call carried about 130k tokens. I estimate that only 40% of that was visible text, and most of the rest appeared to be the model's earlier reasoning.

**Cost.** The six tasks cost about $29.40 at the introductory price that ended on 31 December 2026, or $4.90 per task. At the standard price, which is double, that is about $9.80 per task. These figures are calculated from token counts, not from a bill.

**Headroom.** The gate is worth more than any tuning below it. If the seismic run had recorded the requirements behind its four voided checks, the formula would allow at most about 0.73 instead of 0.28. That is arithmetic, not a result, and my one attempt to reach it failed.

## What I would do next

1. **Merge `view_image`** after repeated runs on several drawing-heavy tasks.
2. **Log requirements on first reading**, one per row, each with its value and clause, before any design work.
3. **Recalculate key numbers blind.** Give a fresh conversation the sources but not the answers, then compare the two in code.
4. **Checkpoint the context.** Replace the history with written notes at about 100k tokens. I have built this, but not run it on a real task.

## Limits

- Only 6 of 29 dev tasks were run. Missing tasks count as 0, so the overall dev score is about 0.05.
- I chose script-graded tasks and avoided the heavy 3D-model ones, so this is not a random sample.
- Every result is a single run. Two more wind runs on MiniMax are left out because they did not finish: one was cancelled, and one ran out of API credit.
- All six tasks are graded by script, so no LLM judge affects these scores. The configured judge was Claude Opus 5.5 for the Gemini runs.
- I used Claude Code to help develop the harness, analyse the logs and draft this writeup.

**The result log, including the failed runs, is in `docs/PLAN.md`.**
