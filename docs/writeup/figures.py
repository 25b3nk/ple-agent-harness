"""Draws the writeup figures (run: python3 docs/writeup/figures.py).

Numbers are copied from the results log in docs/PLAN.md and the graders'
reports for those runs.
"""

import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = pathlib.Path(__file__).parent
INK, SOFT, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
BLUE, ORANGE, PALE = "#257de0", "#f47230", "#cce3fd"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK, "font.size": 10})


def save(fig, name):
  fig.savefig(OUT / name, dpi=200, facecolor="white")
  plt.close(fig)


def canvas(w, h):
  fig = plt.figure(figsize=(w, h))
  ax = fig.add_axes([0, 0, 1, 1])
  ax.set(xlim=(0, w), ylim=(0, h))
  ax.axis("off")
  return fig, ax


def box(ax, x, y, w, h, title, body="", fill="white", edge=AXIS):
  ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.08", fc=fill, ec=edge, lw=1.2))
  if body:
    ax.text(x + w / 2, y + h - 0.26, title, ha="center", va="center", weight="bold", size=10)
    ax.text(x + w / 2, y + (h - 0.4) / 2, body, ha="center", va="center", size=8.5, color=SOFT, linespacing=1.4)
  else:
    ax.text(x + w / 2, y + h / 2, title, ha="center", va="center", weight="bold", size=10)


def arrow(ax, a, b, label="", dx=0, dy=0.13, style="-|>"):
  ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=12, color=SOFT, lw=1.3, shrinkA=2, shrinkB=2))
  if label:
    ax.text((a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy, label, ha="center", va="center", size=8.5, color=SOFT)


def architecture():
  fig, ax = canvas(10, 5)
  ax.text(0.3, 4.68, "Two conversations, one workspace", size=14, weight="bold", va="center")
  box(ax, 0.3, 1.55, 2.3, 2.3, "Task container", "drawings, specs,\nprice lists, templates\n\nPython, no internet\n\noutput/submission.zip")
  ax.add_patch(FancyBboxPatch((3.9, 0.95), 3.3, 3.35, boxstyle="round,pad=0,rounding_size=0.08", fc="#f9f9f9", ec=AXIS, lw=1.2))
  ax.text(5.55, 4.06, "Harness loop", ha="center", va="center", weight="bold")
  box(ax, 4.1, 2.95, 2.9, 0.85, "1. Engineer", "reads, designs, writes deliverables", PALE, BLUE)
  box(ax, 4.1, 2.2, 2.9, 0.42, "\"Is the task finished?\"")
  box(ax, 4.1, 1.1, 2.9, 0.78, "2. Fresh reviewer", "sees only task + final summary", PALE, BLUE)
  arrow(ax, (5.55, 2.95), (5.55, 2.62))
  arrow(ax, (5.55, 2.2), (5.55, 1.88))
  box(ax, 8.2, 2.1, 1.5, 1.2, "Model", "Gemini 3.8\nFlash")
  arrow(ax, (3.9, 3.1), (2.6, 3.1), "run, read, write, view")
  arrow(ax, (2.6, 2.3), (3.9, 2.3), "text, images")
  arrow(ax, (7.2, 2.95), (8.2, 2.95), "history")
  arrow(ax, (8.2, 2.45), (7.2, 2.45), "action")
  ax.text(0.3, 0.45, "Safety nets: retries on failed calls, old tool results trimmed when the context is full, "
          "wrap-up request 4 minutes before the limit.", size=8.5, color=SOFT, va="center")
  save(fig, "fig1-architecture.png")


def style(ax):
  for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
  ax.spines["bottom"].set_color(AXIS)
  ax.tick_params(length=0, colors=SOFT, labelsize=9)
  ax.set_axisbelow(True)


def cost():
  fig, ax = plt.subplots(figsize=(8, 4.8))
  fig.text(0.03, 0.94, "Spending more did not buy a higher score", size=14, weight="bold")
  fig.text(0.03, 0.885, "Dev score against model cost per task, one run per point", size=10, color=SOFT)
  ax.axhline(0.4, color=SOFT, lw=1.5, ls=(0, (6, 4)))
  ax.text(15.9, 0.408, "Ceiling while any must-pass check fails: 0.40", ha="right", size=9, color=SOFT)
  mm = [(0.28, 0.0), (0.68, 0.251), (1.93, 0.260)]
  ax.plot(*zip(*mm), color=ORANGE, lw=2, zorder=2)
  ax.scatter(*zip(*mm), s=70, color=ORANGE, ec="white", lw=2, zorder=3, label="MiniMax-M3.1-Flash, wind-diaphragm-shear, three harness versions")
  # Gemini: standard price from 2027-01-01 (USD 1.50 in, 0.15 cached, 7.50 out per 1M tokens)
  old = {"wind": (8.29, 0.213), "seismic": (6.27, 0.282), "roof deck": (7.24, 0.295), "MV conveyance": (7.05, 0.241),
         "data hall": (14.85, 0.191), "cooling water": (15.10, 0.247)}
  gem = {"wind": (8.62, 0.198), "seismic": (6.16, 0.247), "roof deck": (6.09, 0.257), "MV conveyance": (10.90, 0.261),
         "data hall": (14.10, 0.226), "cooling water": (6.61, 0.292)}
  for k in gem:
    ax.plot(*zip(old[k], gem[k]), color=BLUE, lw=1, alpha=0.35, zorder=2)
  ax.scatter(*zip(*old.values()), s=45, color="white", ec=BLUE, lw=1.5, zorder=3, label="Gemini 3.8 Flash, six tasks, before view_image")
  ax.scatter(*zip(*gem.values()), s=70, color=BLUE, ec="white", lw=2, zorder=4, label="Gemini 3.8 Flash, six tasks, submitted harness (with view_image)")
  place = {"wind": (8, -6), "seismic": (-8, -10), "roof deck": (-8, 0), "MV conveyance": (8, -10), "data hall": (-8, -10), "cooling water": (-8, 4)}
  for k, p in gem.items():
    dx, dy = place[k]
    ax.annotate(k, p, (dx, dy), textcoords="offset points", ha="right" if dx < 0 else "left", size=9)
  ax.annotate("no deliverables: stopped early", mm[0], (10, 1), textcoords="offset points", size=9)
  ax.annotate("plateau: 2.8x\nthe cost, +0.01", mm[2], (-16, -36), textcoords="offset points", size=9)
  ax.set(xlim=(0, 16), ylim=(-0.01, 0.44), yticks=[0, 0.1, 0.2, 0.3, 0.4], xticks=range(0, 17, 2))
  ax.xaxis.set_major_formatter("${x:.0f}")
  ax.set_xlabel("Estimated cost per task (Gemini at its January 2027 standard price)", color=SOFT, size=9)
  ax.grid(axis="y", color=GRID, lw=0.8)
  style(ax)
  fig.legend(loc="upper left", bbox_to_anchor=(0.022, 0.875), ncol=1, frameon=False, fontsize=9, labelcolor=SOFT)
  ax.set_position([0.09, 0.13, 0.87, 0.6])
  save(fig, "fig2-score-vs-cost.png")


def failures():
  rows = [  # task, must-pass requirements recorded (%), feasible in every case, score
      ("cooling-water-flush-plan", None, "Not reported", "0.292"),
      ("mv-conveyance-study", 38, "No", "0.261"),
      ("roof-deck-design", 70, "No", "0.257"),
      ("seismic-diaphragm-shear", 67, "No", "0.247"),
      ("data-hall-device-takeoff", None, "Not reported", "0.226"),
      ("wind-diaphragm-shear", 67, "No", "0.198"),
  ]
  fig, ax = plt.subplots(figsize=(9, 4.4))
  ax.set_position([0.24, 0.1, 0.4, 0.62])
  fig.text(0.03, 0.93, "No task earned the 60% design term", size=14, weight="bold")
  fig.text(0.03, 0.872, "Submitted runs: must-pass requirements that the agent recorded, and whether the design was feasible", size=10, color=SOFT)
  for i, (task, pct, ok, score) in enumerate(rows):
    y = -i
    if pct is None:
      ax.text(1, y, "grader gives no breakdown", va="center", size=9, color=SOFT)
    else:
      ax.barh(y, 100, height=0.42, color="#efefef")
      ax.barh(y, pct, height=0.42, color=BLUE)
      ax.text(102, y, f"{pct}%", va="center", size=9.5)
    ax.text(-3, y, task, ha="right", va="center", size=9.5)
    ax.text(126, y, ok, va="center", size=9.5)
    ax.text(186, y, score, va="center", ha="right", size=9.5)
  for x, t, ha in ((0, "Requirements recorded", "left"), (126, "Feasible in every case", "left"), (186, "Score", "right")):
    ax.text(x, 0.75, t, size=9, color=SOFT, ha=ha, weight="bold")
  ax.set(xlim=(0, 100), ylim=(-5.6, 0.6), yticks=[], xticks=[])
  for s in ax.spines.values():
    s.set_visible(False)
  save(fig, "fig3-failures.png")


def cover():
  fig, ax = canvas(11.2, 5.6)
  ax.text(0.6, 4.85, "Physical-Engineering's Last Exam", size=14, color=SOFT, va="center")
  ax.text(0.6, 3.95, "The gate never opened", size=36, weight="bold", va="center")
  ax.text(0.6, 3.15, "What six tasks taught me about agents that do the engineering\nbut lose the paperwork", size=15, color=SOFT, va="center", linespacing=1.5)
  for i in range(6):
    ax.add_patch(FancyBboxPatch((0.6 + i * 1.7, 0.85), 1.45, 1.1, boxstyle="round,pad=0,rounding_size=0.08", fc="#efefef", ec="none"))
    s = ("0.292", "0.261", "0.257", "0.247", "0.226", "0.198")[i]
    ax.text(0.6 + i * 1.7 + 0.725, 1.4, s, ha="center", va="center", size=17, weight="bold")
  ax.text(0.6, 0.5, "Six dev scores. Each is capped at 0.40 until every must-pass check is met.", size=11, color=SOFT, va="center")
  save(fig, "cover.png")


if __name__ == "__main__":
  architecture()
  cost()
  failures()
  cover()
