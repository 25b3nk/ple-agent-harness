# The gate never opened: good engineering, lost paperwork

- **Repo:** https://github.com/25b3nk/ple-agent-harness
- **Commit SHA:** `[40-CHARACTER SHA]`
- **Primary model_api:** `google-cloud/gemini-3.8-flash`
- **Other model tested:** MiniMax-M3.1-Flash (personal API key, local runs only)
- **Dev score:** 0.247 mean on the 6 tasks run, 0.051 over all 29 (missing tasks count as 0) | $8.75/task | 71 min/task

## Headline finding

On six dev tasks my harness scored 0.20 to 0.29, and every score came from the same place. PLE scores these tasks as `0.4 p + 0.6 G O'`: `p` is the share of checks passed, `O'` is design quality, and `G` is 1 only if every must-pass check is met. **`G` was 0 in all six tasks, in both full sets of runs, so 60% of the marks was never in play.**

The surprise was why. In my first Gemini run of `seismic-diaphragm-shear`, the grader found the design feasible in all seven load scenarios it tested. It still earned nothing for design, because four must-pass checks were voided: the agent had satisfied those requirements but never wrote them in the constraint register that the task asks for. The engineering was good enough; the record of it was not.

Two attempts to fix this with more checking gained at most 0.01. What I learned is mostly about why checking failed.

## 1. Insights and failures

### 1.1 Failure breakdown

![Figure 1: failure breakdown](fig3-failures.png)

Four graders report enough detail to sort the failures of the submitted runs:

- **Unrecorded requirements** appear in all four. In `mv-conveyance-study`, 24 of 39 must-pass requirements were missing from the register. In the seismic task, six must-pass checks were voided this way in every scenario.
- **Wrong numbers** also appear in all four. In `roof-deck-design`, a zone's gravity load was reported as 56 psf and re-derived as 104 psf. The seismic design was cheaper than in the first run, but its wall base anchors were overloaded in six of seven scenarios.
- **Format errors** were minor.

The other two graders return almost no detail, so I leave them unsorted.

### 1.2 Ablations

Each row is one run, so differences of a few hundredths may be noise.

| Change | Task and model | Score |
|---|---|---|
| Baseline loop | wind, MiniMax-M3.1-Flash | 0.000 |
| + confirm before finishing, shorter call timeout | wind, MiniMax | 0.000 → **0.251** |
| + self-review in the same conversation | wind, MiniMax | 0.251 → 0.260 |
| + requirement sweep (not merged) | seismic, Gemini | 0.282 → **0.235** |
| + `view_image` (submitted) | six tasks, Gemini | mean 0.245 → 0.247 |

**Asking "are you finished?" was the only clear win.** MiniMax sometimes announced its next step in plain text ("Now I'll build the solver") and stopped, leaving no deliverables. One question fixed it.

**The first self-review agreed with itself.** Its own checker reported 127 passes and 0 failures on a design that failed in every scenario. It had reused the author's reading of the documents: one embed too few per panel, and line loads in kip/ft under a plf heading. I moved the review to a fresh conversation and told it to check units and recount from the rule's wording. Both errors were gone in the next run, although that run also changed model, so it is not a clean comparison.

**The requirement sweep covered everything and found nothing.** After the seismic result, I added a step that reads the documents one by one and lists every requirement. Code then sends the model back if a document was skipped or an item is unresolved. It reported 37 of 37 documents covered with nothing open. Must-pass requirements credited went from 70% to 67%, and the same four checks failed again. Three as-built opening sizes had been merged into one row with no dimensions, and capacities read from vendor tables were never listed.

The lesson: **code can prove that an agent opened every document, but not that it noticed what was in it.**

**Letting the model see saved compute, not marks.** Seven PDFs in `cooling-water-flush-plan` are pure scans, and without an image tool the model wrote its own code to read them. I added `view_image` and re-ran all six tasks:

| Task | Score | Minutes | Tokens (M) | Images viewed |
|---|---|---|---|---|
| `cooling-water-flush-plan` | 0.247 → 0.292 | 124 → 59 | 47 → 22 | 7 |
| `mv-conveyance-study` | 0.241 → 0.261 | 62 → 75 | 25 → 40 | 0 |
| `roof-deck-design` | 0.295 → 0.257 | 94 → 47 | 24 → 20 | 2 |
| `seismic-diaphragm-shear` | 0.282 → 0.247 | 110 → 48 | 21 → 23 | 4 |
| `data-hall-device-takeoff` | 0.191 → 0.226 | 98 → 114 | 68 → 54 | 110 |
| `wind-diaphragm-shear` | 0.213 → 0.198 | 55 → 84 | 31 → 33 | 19 |
| **Mean score, total time and tokens** | **0.245 → 0.247** | **543 → 428** | **217 → 191** | **142** |

Three scores rose and three fell. `mv-conveyance-study` is a useful control: it gained 0.020 without viewing a single image, so changes of that size are noise. The two tasks that depend most on scans and drawings, cooling water and data hall, both improved, but one run each cannot prove the tool did it. I submit this version because it scored no worse and used 12% fewer tokens, most of that saving from cooling water.

## 2. Architecture and reasoning

![Figure 2: architecture](fig1-architecture.png)

It is a small loop around one model with four tools: run a command, read a file, write a file, view an image. A fifth tool appears when a task brings its own tool server. Three choices matter:

1. **Confirm before finishing.** A reply without a tool call normally ends a run. The harness first asks whether the task is really finished.
2. **Review in a fresh conversation.** When the model says it is done, a new conversation starts with only the task and the final summary. It is told that the summary is a claim, not evidence, and must find and fix errors.
3. **Survive long runs.** Failed calls are retried, old tool results are trimmed when the context is full, and the model is asked to wrap up four minutes before the limit.

Nothing in the harness depends on a task's name or a grader's checks.

### One run beside an engineer's workflow

I am a software engineer, not a licensed structural engineer. The right-hand side is my understanding of ordinary practice and has not been reviewed by a licensed engineer. The run is the first Gemini run of `seismic-diaphragm-shear`, 197 steps in 110 minutes. It predates `view_image`, so its trajectory is in the git history, not in the submitted `artifacts/`. I chose it because its design was feasible and it still earned nothing for design.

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

## 3. Two models

Both models ran `wind-diaphragm-shear`.

| | MiniMax-M3.1-Flash | Gemini 3.8 Flash |
|---|---|---|
| Score | 0.260 | 0.213 |
| Input tokens (cached) | 107.9M (99.8%) | 30.8M (97%) |
| Output tokens | 475k | 342k |
| Time | 129 min | 55 min |
| Cost (Gemini at standard price) | about $1.93 | about $8.29 |
| Must-pass requirements credited | 85% | 76% |
| Main errors | Embed count, units | Reported shears and wall reactions |

Both runs predate `view_image`, and MiniMax used the earlier self-review, so this compares two systems, not just two models. The failures still differ in kind: MiniMax slipped on counts and units, while Gemini's reported forces disagreed with the grader's re-analysis. Neither opened the gate.

## 4. Efficiency and scaling

![Figure 3: score against cost](fig2-score-vs-cost.png)

**More compute did not help.** On the wind task with MiniMax, 3.6 times the tokens, at 2.8 times the cost, bought 0.01. Among the submitted runs, the most token-hungry (`data-hall-device-takeoff`, 54M) scored second lowest. The longest submitted run took 114 minutes, well inside the 6-hour limit.

**Most tokens are repeats.** The six submitted runs used 189.3M input tokens, 96% of them cached, because every call resends the history. In the run I measured, the average call carried about 130k tokens. I estimate that only 40% of that was visible text, and most of the rest appeared to be the model's earlier reasoning.

**Cost.** At the standard price from January 2027, the six submitted runs cost about $52.50, or $8.75 per task, against $58.80 without `view_image`. December's introductory price was half that. These figures are calculated from token counts, not from a bill.

**Headroom.** The gate is worth more than any tuning below it. If the first seismic run had recorded the requirements behind its four voided checks, the formula would allow at most about 0.73 instead of 0.28. That is arithmetic, not a result, and my one attempt to reach it failed.

## 5. Reproducibility and limits

`kit check` ends with "ready to submit" on this commit, and `kit artifacts` accepts all six tasks. Its warnings are the 23 missing tasks and documentation edits made after the runs. The harness code is unchanged since the submitted artifacts were made. `docs/PLAN.md` logs every run, including the failures.

- Only 6 of 29 dev tasks were run.
- I chose script-graded tasks and avoided the heavy 3D-model ones, so this is not a random sample.
- Every result is a single run per version. Two more wind runs on MiniMax are left out because they did not finish: one was cancelled, and one ran out of API credit.
- All six tasks are graded by script, so no LLM judge affects these scores. The configured judge was Claude Opus 5.5 for the Gemini runs and MiniMax-M3.1-Flash for the MiniMax runs.
- I used Claude Code to help develop the harness, analyse the logs and draft this writeup.

## What I would do next

1. **Log requirements on first reading**, one per row, each with its value and clause, before any design work.
2. **Recalculate key numbers blind.** Give a fresh conversation the sources but not the answers, then compare the two in code.
3. **Checkpoint the context.** Replace the history with written notes at about 100k tokens. I have built this, but not run it on a real task.
4. **Repeat runs.** Three per task would show which of these differences are real.
