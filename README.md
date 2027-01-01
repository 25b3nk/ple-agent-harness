# ple-agent-harness

An autonomous agent harness for [Physical-Engineering's Last Exam (PLE)](https://github.com/google-research/ple): 85 long-horizon structural, civil, electrical and mechanical engineering tasks, graded by scripted checks and an LLM rubric judge.

This is an entry for the Kaggle hackathon [Google - Agent Harness on Physical-Engineering's Last Exam](https://www.kaggle.com/competitions/physical-engineerings-last-exam).

> **Status:** six of the 29 dev tasks run on `google-cloud/gemini-3.8-flash`, scoring 0.20 to 0.29. The harness started from the `minimal` sample in the PLE repo and adds a finish confirmation, a self-review in a fresh conversation, an image viewer and MCP support. Results are in `docs/PLAN.md`.

## Layout

| Path | Purpose |
|---|---|
| `submission.yaml` | Model (`model_api`), build (`install`) and start (`serve`) commands |
| `serve.py` | Entry point: serves the PLE WebSocket protocol on `$PORT` |
| `harness.py` | The agent loop (`solve(session)`) and its tools |
| `taskbridge.py` | PLE serve-protocol library, vendored unchanged from the PLE samples |
| `artifacts/` | Dev-set outputs from `eval/run.py` (committed for submission) |
| `docs/PLAN.md` | Plan, milestones and the submission checklist |
| `docs/writeup/` | The Kaggle writeup and its figures |
| `docs/adr/` | Architecture decision records |

## Running it

The PLE benchmark repo is cloned as a sibling at `../ple-bench`. All commands run from there.

```bash
cd ../ple-bench
uv tool install harbor==0.20.0 --with websockets   # once

# Keys (HF_TOKEN, MODEL_PROXY_* or a personal model key, JUDGE_*) go in ple-bench/local.env, never in this repo
uv run python -m kit check ../ple-agent-harness --env-file local.env                        # build + smoke + MCP checks
uv run python eval/run.py ../ple-agent-harness --env-file local.env --tasks wind-diaphragm-shear   # one task
uv run python eval/run.py ../ple-agent-harness --env-file local.env                         # full dev set -> artifacts/
uv run python -m kit artifacts ../ple-agent-harness                                         # validate artifacts/
```

## Testing

The feedback loop has four tiers, cheapest first. The full rules are in `.claude/skills/ple-eval/SKILL.md`.

| Tier | Command | Needs |
|---|---|---|
| 0 | `scripts/test.sh`: unit tests of the agent loop with a fake session and a scripted model | nothing (no Docker, no keys) |
| 1 | `kit check`: build, smoke and MCP checks | Docker + model |
| 2 | `eval/run.py --tasks <subset>`: real scores on a few tasks | model (+ judge) |
| 3 | `eval/run.py`: full 29-task dev set, writes `artifacts/` | model + judge, hours |

`scripts/summarize_run.py <run> [--compare <run>] [--log "<change>"]` prints score, tokens, time and cost per task, and appends each experiment to the results log in `docs/PLAN.md`.

## License

Apache-2.0 (see `LICENSE`). `serve.py`, `harness.py` and `taskbridge.py` are derived from Google's PLE sample submissions and keep their original copyright headers.
