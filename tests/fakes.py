"""Test doubles for Tier 0: a fake taskbridge.Session and a scripted fake model.

No Docker, network, or API key needed. A test lists the model's replies (or
exceptions) in order; FakeModel serves them and records every request, so tests
can assert on what the harness sent (messages, tool_choice, ...).
"""

import json

import httpx2 as httpx  # the HTTP library openai 3.x depends on
import openai
from openai.types.chat import ChatCompletion

import taskbridge


class FakeSession:
  """In-memory stand-in for taskbridge.Session.

  `clock` is a list of time_left() values returned in order (the last repeats),
  or None for a task with no time limit.
  """

  def __init__(self, instruction="Do the task.", workdir="/app", clock=None,
               files=None, exec_results=None):
    self.instruction = instruction
    self.workdir = workdir
    self.final_message = ""
    self.files = dict(files or {})  # path -> bytes
    self.exec_results = dict(exec_results or {})  # command -> (code, output)
    self.commands, self.logs, self.usages = [], [], []
    self._clock = list(clock) if clock is not None else None

  def time_left(self):
    if self._clock is None:
      return None
    return self._clock.pop(0) if len(self._clock) > 1 else self._clock[0]

  async def exec(self, command, timeout_sec=120):
    self.commands.append(command)
    code, output = self.exec_results.get(command, (0, ""))
    return {"exit_code": code, "output": output, "truncated": False,
            "timed_out": False}

  async def read_file(self, path):
    if path not in self.files:
      raise taskbridge.TaskError(f"no such file: {path}")
    return self.files[path]

  async def write_file(self, path, data, append=False):
    data = data.encode() if isinstance(data, str) else data
    self.files[path] = (self.files.get(path, b"") if append else b"") + data
    return len(data)

  async def log(self, text):
    self.logs.append(text)

  async def usage(self, model, input_tokens, output_tokens,
                  cache_read_tokens=0):
    self.usages.append((model, input_tokens, output_tokens, cache_read_tokens))


def reply(content=None, tool_calls=(), finish_reason=None, usage=(100, 20)):
  """Builds a ChatCompletion. tool_calls: (name, args) with args a dict or raw str."""
  calls = [
      {"id": f"call_{i}", "type": "function",
       "function": {"name": name,
                    "arguments": args if isinstance(args, str)
                    else json.dumps(args)}}
      for i, (name, args) in enumerate(tool_calls)
  ]
  message = {"role": "assistant", "content": content}
  if calls:
    message["tool_calls"] = calls
  return ChatCompletion.model_validate({
      "id": "chatcmpl-fake", "object": "chat.completion", "created": 0,
      "model": "fake",
      "choices": [{"index": 0, "message": message,
                   "finish_reason": finish_reason
                   or ("tool_calls" if calls else "stop")}],
      "usage": {"prompt_tokens": usage[0], "completion_tokens": usage[1],
                "total_tokens": sum(usage)} if usage else None,
  })


_REQ = httpx.Request("POST", "https://fake.invalid/v1/chat/completions")


def api_error(status, message="error"):
  """An openai.APIError with an HTTP status (None: connection dropped)."""
  if status is None:
    return openai.APIConnectionError(request=_REQ)
  cls = {400: openai.BadRequestError, 429: openai.RateLimitError}.get(
      status, openai.InternalServerError if status >= 500 else openai.APIStatusError)
  return cls(message, response=httpx.Response(status, request=_REQ), body=None)


class FakeModel:
  """Async replacement for client.chat.completions.create."""

  def __init__(self, script):
    self.script = list(script)
    self.requests = []

  async def __call__(self, **kwargs):
    # Deep-copy what was sent: the harness mutates its messages list later.
    self.requests.append(json.loads(json.dumps(kwargs, default=str)))
    if not self.script:
      raise AssertionError("harness made more model calls than scripted")
    item = self.script.pop(0)
    if isinstance(item, BaseException):
      raise item
    return item
