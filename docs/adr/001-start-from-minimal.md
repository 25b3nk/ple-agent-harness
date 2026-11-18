# ADR-001: Start from the `minimal` sample, split into serve.py + harness.py

- **Date:** 2026-11-18
- **Status:** accepted

## Context
PLE ships eight sample entries. The Writeup is judged largely on controlled ablations ("added X, dev score went from A to B"), so the starting point should be a small, fully understood baseline. The Kaggle submission requirements name both `serve.py` and `harness.py` at the repo root.

## Options
1. `minimal`: one tool-calling loop (bash/read_file/write_file), about 370 lines, on Gemini 3.8 Flash.
2. `custom-openai`: full-featured reference (MCP tools, streaming, compaction, deadline-aware retries), about 1,800 lines.
3. Adapters for existing agents (`pi-opus`, `hermes-opus`, `agy-gemini`).

## Decision
Start from `minimal`. Move its agent loop into `harness.py` (`solve(session)`), and keep `serve.py` as a thin entry point that calls `taskbridge.run(solve)`. Treat `custom-openai` as a parts bin to borrow from, one ablation at a time. Keep `taskbridge.py` unchanged from upstream.

## Consequences
- Every added feature is a measurable ablation on top of a clean baseline.
- The early baseline score will be low. MCP tools (needed by the 12 world tasks: email, documents, spreadsheets, CAD) are the first known gap.
- Adapters are skipped for now. They hide the loop, which makes ablations and the engineering-reasoning analysis harder.
