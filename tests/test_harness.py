"""Tier 0: agent-loop behaviour with a fake session and a scripted model."""

import asyncio

import pytest

import harness
from fakes import FakeSession, api_error, reply


def run(coro):
  return asyncio.run(coro)


# --- loop basics -----------------------------------------------------------


def test_answer_without_tools_is_final_message(model):
  fake = model([reply("All done: memo at /app/out.md")])
  s = FakeSession()
  assert run(harness.solve(s)) == "All done: memo at /app/out.md"
  assert s.final_message == "All done: memo at /app/out.md"
  sent = fake.requests[0]["messages"]
  assert sent[0]["role"] == "system" and "/app" in sent[0]["content"]
  assert sent[1] == {"role": "user", "content": "Do the task."}


def test_usage_reported_every_call(model):
  model([reply(tool_calls=[("bash", {"command": "ls"})], usage=(500, 50)),
         reply("done", usage=(700, 30))])
  s = FakeSession()
  run(harness.solve(s))
  assert [u[1:3] for u in s.usages] == [(500, 50), (700, 30)]


def test_bash_runs_in_container_and_result_goes_back(model):
  fake = model([reply(tool_calls=[("bash", {"command": "ls /app"})]),
                reply("done")])
  s = FakeSession(exec_results={"ls /app": (0, "task.md\n")})
  run(harness.solve(s))
  assert s.commands == ["ls /app"]
  tool_msg = fake.requests[1]["messages"][-1]
  assert tool_msg["role"] == "tool" and tool_msg["tool_call_id"] == "call_0"
  assert tool_msg["content"].startswith("exit code 0\ntask.md")


def test_write_then_read_roundtrip(model):
  fake = model([
      reply(tool_calls=[("write_file", {"path": "/app/a.txt", "content": "hi"})]),
      reply(tool_calls=[("read_file", {"path": "/app/a.txt"})]),
      reply("done"),
  ])
  s = FakeSession()
  run(harness.solve(s))
  assert s.files["/app/a.txt"] == b"hi"
  assert fake.requests[2]["messages"][-1]["content"] == "hi"


def test_multiple_tool_calls_in_one_turn_all_answered(model):
  fake = model([reply(tool_calls=[("bash", {"command": "a"}),
                                  ("bash", {"command": "b"})]),
                reply("done")])
  s = FakeSession()
  run(harness.solve(s))
  tools = [m for m in fake.requests[1]["messages"] if m["role"] == "tool"]
  assert [m["tool_call_id"] for m in tools] == ["call_0", "call_1"]


def test_minutes_left_appended_when_time_limited(model):
  fake = model([reply(tool_calls=[("bash", {"command": "ls"})]), reply("done")])
  run(harness.solve(FakeSession(clock=[3600])))
  assert fake.requests[1]["messages"][-1]["content"].endswith("[60 minutes left]")


# --- tool errors go back to the model, never crash the loop ---------------------


@pytest.mark.parametrize("args,expect", [
    ("{not json", "not a JSON object"),
    ("[1, 2]", "not a JSON object"),
])
def test_bad_arguments_are_reported_and_canonicalised(model, args, expect):
  fake = model([reply(tool_calls=[("bash", args)]), reply("done")])
  run(harness.solve(FakeSession()))
  msgs = fake.requests[1]["messages"]
  assert expect in msgs[-1]["content"]
  # history stays valid for strict endpoints
  assert msgs[-2]["tool_calls"][0]["function"]["arguments"] == "{}"


def test_unknown_tool_and_missing_arg_and_missing_file(model):
  fake = model([reply(tool_calls=[("nope", {}), ("bash", {}),
                                  ("read_file", {"path": "/missing"})]),
                reply("done")])
  run(harness.solve(FakeSession()))
  out = [m["content"] for m in fake.requests[1]["messages"] if m["role"] == "tool"]
  assert "no tool named nope" in out[0]
  assert "KeyError" in out[1]
  assert "TaskError" in out[2]


def test_long_tool_output_is_clipped_in_the_middle():
  text = "A" * 15_000 + "B" * 15_000
  out = harness.clip(text)
  assert len(out) < len(text) and out.startswith("A") and out.rstrip().endswith("B")
  assert "characters cut" in out
  assert harness.clip("short") == "short"


# --- deadlines ------------------------------------------------------------------


def test_wrap_up_near_deadline_forces_summary(model):
  fake = model([reply("Summary: partial results in /app/out")])
  s = FakeSession(clock=[harness.WRAP_UP_SEC - 1])
  assert run(harness.solve(s)) == "Summary: partial results in /app/out"
  req = fake.requests[0]
  assert req["tool_choice"] == "none"
  assert req["messages"][-1] == harness.WRAP_UP


def test_wrap_up_returns_even_if_model_still_calls_tools(model):
  model([reply("almost", tool_calls=[("bash", {"command": "ls"})])])
  s = FakeSession(clock=[10])
  assert run(harness.solve(s)) == "almost"


# --- retries and context overflow -------------------------------------------------


@pytest.mark.parametrize("status", [429, 500, 503, None])
def test_transient_errors_retry(model, status):
  model([api_error(status), reply("done")])
  s = FakeSession()
  assert run(harness.solve(s)) == "done"
  assert any("model call failed" in line for line in s.logs)


def test_non_retryable_400_raises(model):
  model([api_error(400, "invalid tool schema")])
  with pytest.raises(Exception):
    run(harness.solve(FakeSession()))


def test_retries_give_up_after_retry_waits(model):
  model([api_error(503)] * (len(harness.RETRY_WAITS) + 1))
  with pytest.raises(Exception):
    run(harness.solve(FakeSession()))


def test_context_full_cuts_old_tool_results_then_retries(model):
  big = "x" * 5000
  fake = model([
      reply(tool_calls=[("bash", {"command": "cat big"})]),
      api_error(400, "prompt is too long: 300000 tokens"),
      reply("done"),
  ])
  s = FakeSession(exec_results={"cat big": (0, big)})
  assert run(harness.solve(s)) == "done"
  tool_msg = [m for m in fake.requests[2]["messages"] if m["role"] == "tool"][0]
  assert len(tool_msg["content"]) < 2 * harness.CUT_KEEP
  assert any("context full" in line for line in s.logs)


# --- empty / truncated replies ----------------------------------------------------


def test_empty_reply_is_nudged(model):
  fake = model([reply(""), reply("done")])
  assert run(harness.solve(FakeSession())) == "done"
  assert "Continue the task" in fake.requests[1]["messages"][-1]["content"]


def test_cut_off_reply_is_continued_and_concatenated(model):
  model([reply("Part one, ", finish_reason="length"), reply("part two.")])
  assert run(harness.solve(FakeSession())) == "Part one, part two."


def test_gives_up_after_max_nudges(model):
  model([reply("")] * (harness.MAX_NUDGES + 1))
  s = FakeSession()
  assert run(harness.solve(s)) == ""


# --- confirm before finishing -------------------------------------------------


def test_text_reply_is_confirmed_before_finishing(model, monkeypatch):
  monkeypatch.setattr(harness, "CONFIRM_FINISH", True)
  fake = model([reply("Now I'll build the solver."),
                reply(tool_calls=[("bash", {"command": "ls"})]),
                reply("Done: memo at /app/out.md"),
                reply("Summary: memo at /app/out.md")])
  s = FakeSession()
  assert run(harness.solve(s)) == "Summary: memo at /app/out.md"
  asks = [r["messages"][-1]["content"] for r in fake.requests
          if r["messages"][-1]["role"] == "user"]
  assert sum("Is the task finished?" in a for a in asks) == 2


def test_confirm_not_asked_during_wrap_up(model, monkeypatch):
  monkeypatch.setattr(harness, "CONFIRM_FINISH", True)
  fake = model([reply("summary")])
  assert run(harness.solve(FakeSession(clock=[10]))) == "summary"
  assert len(fake.requests) == 1


# --- self-review before finishing ----------------------------------------------


def count_asks(fake, text):
  """How often a user message containing `text` is in the final conversation."""
  return sum(text in m["content"] for m in fake.requests[-1]["messages"]
             if m["role"] == "user")


def test_review_runs_once_after_the_model_confirms(model, monkeypatch):
  monkeypatch.setattr(harness, "CONFIRM_FINISH", True)
  monkeypatch.setattr(harness, "SELF_REVIEW", True)
  fake = model([reply("Now I'll build the solver."),  # announcement: confirm
                reply(tool_calls=[("bash", {"command": "build"})]),
                reply("Done."),  # confirm
                reply("Yes, finished."),  # review
                reply(tool_calls=[("bash", {"command": "check"})]),
                reply("All checks pass."),  # confirm, no second review
                reply("Final summary.")])
  s = FakeSession()
  assert run(harness.solve(s)) == "Final summary."
  assert s.commands == ["build", "check"]
  assert count_asks(fake, "independent checker") == 1
  assert count_asks(fake, "Is the task finished?") == 1  # only the review's own
  assert "self-review started" in s.logs


def test_review_starts_a_new_conversation(model, monkeypatch):
  monkeypatch.setattr(harness, "SELF_REVIEW", True)
  fake = model([reply(tool_calls=[("bash", {"command": "build"})]),
                reply("Built {it}, 3 embeds."), reply("Reviewed.")])
  s = FakeSession(instruction="Design {x} per the spec.")
  assert run(harness.solve(s)) == "Reviewed."
  sent = fake.requests[-1]["messages"]
  assert [m["role"] for m in sent] == ["system", "user"]
  # braces in the task or summary are passed through as they are
  assert "Design {x} per the spec." in sent[1]["content"]
  assert "Built {it}, 3 embeds." in sent[1]["content"]


def test_review_works_without_confirm(model, monkeypatch):
  monkeypatch.setattr(harness, "SELF_REVIEW", True)
  fake = model([reply("Done."), reply("Reviewed.")])
  assert run(harness.solve(FakeSession())) == "Reviewed."
  assert count_asks(fake, "independent checker") == 1


def test_review_skipped_when_time_is_short(model, monkeypatch):
  monkeypatch.setattr(harness, "SELF_REVIEW", True)
  fake = model([reply("Done.")])
  clock = [harness.REVIEW_MIN_SEC - 1]
  assert run(harness.solve(FakeSession(clock=clock))) == "Done."
  assert len(fake.requests) == 1
