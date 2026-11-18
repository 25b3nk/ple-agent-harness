#!/usr/bin/env python3
"""Summarise an eval/run.py run and optionally log it to docs/PLAN.md.

Usage (stdlib only):
  scripts/summarize_run.py ../ple-bench/runs/<run>                       # table
  scripts/summarize_run.py ../ple-bench/runs/<run> --compare <older-run>  # per-task delta
  scripts/summarize_run.py ../ple-bench/runs/<run> --log "added verifier pass"
  scripts/summarize_run.py ... --price-in 0.30 --price-out 2.50 [--price-cache 0.03]  # USD per 1M tokens

Reads results.json (written by eval/run.py: top-level score/model/judge_model/
complete/unmeasured and per-task id/score/measured/status/kind/seconds/tokens).
"""

import argparse
import datetime
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PLAN = ROOT / "docs" / "PLAN.md"
LOG_HEADER = "| Date | Change | Model | Tasks | Score | Tokens / cost | Notes |"


def load(run):
  path = pathlib.Path(run)
  path = path / "results.json" if path.is_dir() else path
  return json.loads(path.read_text(encoding="utf-8"))


def tok(t, k):
  return (t or {}).get(k, 0) or 0


def cost(tokens, args):
  if args.price_in is None or args.price_out is None:
    return None
  fresh = max(tok(tokens, "input") - tok(tokens, "cache"), 0)
  cache_price = args.price_cache if args.price_cache is not None else args.price_in
  return (fresh * args.price_in + tok(tokens, "cache") * cache_price
          + tok(tokens, "output") * args.price_out) / 1e6


def human(n):
  return f"{n / 1e6:.2f}M" if n >= 1e6 else f"{n / 1e3:.0f}k" if n >= 1e3 else str(n)


def summarise(res, args, base=None):
  tasks = res.get("tasks", [])
  prev = {t["id"]: t for t in (base or {}).get("tasks", [])}
  rows, tot_in, tot_out, tot_cache, tot_sec, tot_cost = [], 0, 0, 0, 0.0, 0.0
  for t in sorted(tasks, key=lambda t: (t.get("score", 0), t["id"])):
    tk = t.get("tokens")
    c = cost(tk, args)
    tot_in, tot_out, tot_cache = (tot_in + tok(tk, "input"), tot_out + tok(tk, "output"),
                                  tot_cache + tok(tk, "cache"))
    tot_sec += t.get("seconds") or 0
    tot_cost += c or 0
    delta = ""
    if t["id"] in prev:
      d = t.get("score", 0) - prev[t["id"]].get("score", 0)
      delta = f"{d:+.3f}" if abs(d) >= 0.0005 else "="
    rows.append([
        t["id"], f"{t.get('score', 0):.3f}", delta,
        "" if t.get("measured") else "UNMEASURED",
        t.get("kind", ""), f"{(t.get('seconds') or 0) / 60:.0f}m",
        human(tok(tk, "input")), human(tok(tk, "output")),
        f"${c:.2f}" if c is not None else "",
        (t.get("status") or "")[:50],
    ])
  head = ["task", "score", "Δ" if base else "", "", "kind", "time", "in", "out",
          "cost", "status"]
  widths = [max(len(str(r[i])) for r in rows + [head]) for i in range(len(head))]
  fmt = lambda r: "  ".join(str(v).ljust(w) for v, w in zip(r, widths)).rstrip()
  print(fmt(head))
  for r in rows:
    print(fmt(r))
  n = len(tasks)
  mean = res.get("score", 0.0)
  print()
  print(f"model={res.get('model')}  judge={res.get('judge_model')}  tasks={n}  "
        f"complete={res.get('complete')}")
  line = (f"mean score {mean:.3f}"
          + (f" (base {base.get('score', 0):.3f}, Δ {mean - base.get('score', 0):+.3f})" if base else "")
          + f" | tokens in {human(tot_in)} (cache {human(tot_cache)}) out {human(tot_out)}"
          + f" | agent time {tot_sec / 3600:.1f} h")
  if args.price_in is not None:
    line += f" | cost ${tot_cost:.2f} (${tot_cost / max(n, 1):.2f}/task)"
  print(line)
  if res.get("unmeasured"):
    print(f"WARNING unmeasured (count as 0): {', '.join(res['unmeasured'])}")
  return {"mean": mean, "n": n, "in": tot_in, "out": tot_out, "cost": tot_cost,
          "ids": [t["id"] for t in tasks]}


def append_log(res, s, args):
  text = PLAN.read_text(encoding="utf-8")
  if LOG_HEADER not in text:
    sys.exit(f"results log table not found in {PLAN}")
  ids = s["ids"]
  tasks = ",".join(ids) if len(ids) <= 3 else f"{len(ids)} tasks"
  spend = f"{human(s['in'])} in / {human(s['out'])} out"
  if args.price_in is not None:
    spend += f" / ${s['cost']:.2f}"
  notes = f"run `{pathlib.Path(args.run).name}`; judge {res.get('judge_model')}"
  if res.get("unmeasured"):
    notes += f"; {len(res['unmeasured'])} unmeasured"
  if args.note:
    notes += f"; {args.note}"
  row = (f"| {datetime.date.today().isoformat()} | {args.log} | {res.get('model')} | "
         f"{tasks} | {s['mean']:.3f} | {spend} | {notes} |")
  lines = text.splitlines()
  i = lines.index(LOG_HEADER) + 2  # skip header + separator
  # drop the "not run yet" placeholder once real rows exist
  if i < len(lines) and "not run yet" in lines[i]:
    del lines[i]
  while i < len(lines) and lines[i].startswith("|"):
    i += 1
  lines.insert(i, row)
  PLAN.write_text("\n".join(lines) + "\n", encoding="utf-8")
  print(f"\nlogged to {PLAN.relative_to(ROOT)}: {row}")


def main(argv=None):
  p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
  p.add_argument("run", help="run dir (or its results.json)")
  p.add_argument("--compare", metavar="RUN", help="baseline run to diff against")
  p.add_argument("--log", metavar="CHANGE", help="append a row to docs/PLAN.md results log")
  p.add_argument("--note", default="", help="extra note for the logged row")
  p.add_argument("--price-in", type=float, help="USD per 1M input tokens")
  p.add_argument("--price-out", type=float, help="USD per 1M output tokens")
  p.add_argument("--price-cache", type=float, help="USD per 1M cached input tokens")
  args = p.parse_args(argv)
  res = load(args.run)
  base = load(args.compare) if args.compare else None
  s = summarise(res, args, base)
  if args.log:
    append_log(res, s, args)


if __name__ == "__main__":
  main()
