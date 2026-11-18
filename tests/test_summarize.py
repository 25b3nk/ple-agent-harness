"""Tier 0: scripts/summarize_run.py on a synthetic results.json."""

import importlib.util
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("summarize_run", ROOT / "scripts" / "summarize_run.py")
sr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sr)


def results(tmp_path, name, scores):
  run = tmp_path / name
  run.mkdir()
  (run / "results.json").write_text(json.dumps({
      "submission": "ple-agent-harness", "model": "google-cloud/gemini-3.8-flash",
      "score": sum(scores.values()) / len(scores), "complete": False,
      "unmeasured": ["b"], "judge_model": "claude-opus-5-5",
      "tasks": [{"id": k, "score": v, "measured": k != "b", "kind": "graded",
                 "status": "graded", "seconds": 600,
                 "tokens": {"input": 1_000_000, "cache": 500_000, "output": 10_000}}
                for k, v in scores.items()],
  }))
  return run


def test_summary_cost_and_compare(tmp_path, capsys):
  old = results(tmp_path, "old", {"a": 0.2, "b": 0.0})
  new = results(tmp_path, "new", {"a": 0.5, "b": 0.0})
  sr.main([str(new), "--compare", str(old), "--price-in", "1", "--price-out", "10",
           "--price-cache", "0.1"])
  out = capsys.readouterr().out
  assert "+0.300" in out and "Δ +0.150" in out
  # per task: 0.5M fresh*$1 + 0.5M cache*$0.1 + 0.01M out*$10 = 0.5+0.05+0.1
  assert "$0.65" in out and "cost $1.30" in out
  assert "WARNING unmeasured" in out


def test_log_appends_row_and_drops_placeholder(tmp_path, monkeypatch):
  plan = tmp_path / "PLAN.md"
  plan.write_text("# Plan\n\n## Results log\n\n" + sr.LOG_HEADER +
                  "\n|---|---|---|---|---|---|---|\n| — | baseline | — | — | — | — | not run yet |\n")
  monkeypatch.setattr(sr, "PLAN", plan)
  monkeypatch.setattr(sr, "ROOT", tmp_path)
  run = results(tmp_path, "r1", {"a": 0.4, "b": 0.0})
  sr.main([str(run), "--log", "baseline minimal"])
  sr.main([str(run), "--log", "second"])
  rows = [l for l in plan.read_text().splitlines() if l.startswith("| 20")]
  assert len(rows) == 2 and "baseline minimal" in rows[0] and "second" in rows[1]
  assert "not run yet" not in plan.read_text()
  assert "| a,b | 0.200 |" in rows[0]
