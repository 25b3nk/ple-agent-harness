"""Tier 0: MCP servers, through the real MCPClient and a fake HTTP server."""

import asyncio
import base64
import json

import harness
import mcptools
import taskbridge
from fakes import FakeSession, reply

SCHEMA = {"type": "object", "properties": {"id": {"type": "integer"}}}


class McpSession(FakeSession):
  """FakeSession whose http() answers as one MCP server named `apps`."""

  def __init__(self, result=None, down=0, about="Looks up a part.", **kw):
    super().__init__(**kw)
    self.mcp_servers = [{"name": "apps", "url": "http://127.0.0.1:8000/mcp/"}]
    self.result = result or {"content": [{"type": "text", "text": "M12"}]}
    self.down, self.about, self.calls = down, about, []

  async def http(self, url, method, headers, body, timeout_sec=120):
    if self.down:
      self.down -= 1
      raise taskbridge.TaskError("connection refused")
    message = json.loads(body)
    if message["method"] == "tools/call":
      self.calls.append(message["params"])
    result = {
        "initialize": {"protocolVersion": "2025-06-18"},
        "tools/list": {"tools": [{"name": "part", "description": self.about,
                                  "inputSchema": SCHEMA}]},
        "tools/call": self.result,
    }.get(message["method"], {})
    answer = {"jsonrpc": "2.0", "id": message.get("id"), "result": result}
    return {"status": 200, "headers": {}, "truncated": False,
            "body": json.dumps(answer).encode()}


def call(arguments, server="apps", tool="part"):
  return reply(tool_calls=[("mcp_call", {"server": server, "tool": tool,
                                         "arguments": arguments})])


def solve(model, session, *replies):
  fake = model([*replies, reply("done")])
  assert asyncio.run(harness.solve(session)) == "done"
  return fake, fake.requests[-1]["messages"][-1]["content"]


def test_tools_are_listed_and_called(model):
  s = McpSession()
  fake, result = solve(model, s, call('{"id": 7}'))
  first = fake.requests[0]
  system = first["messages"][0]["content"]
  assert "Server apps:" in system and "- part: Looks up a part." in system
  assert json.dumps(SCHEMA) in system
  assert [t["function"]["name"] for t in first["tools"]][-1] == "mcp_call"
  assert s.calls == [{"name": "part", "arguments": {"id": 7}}]
  assert result == "M12"


def test_tasks_without_servers_are_unchanged(model):
  fake, _ = solve(model, FakeSession())
  names = [t["function"]["name"] for t in fake.requests[0]["tools"]]
  assert names == ["bash", "read_file", "write_file", "view_image"]
  assert "MCP" not in fake.requests[0]["messages"][0]["content"]


def test_arguments_may_be_an_object(model):
  s = McpSession()
  solve(model, s, call({"id": 7}))
  assert s.calls[0]["arguments"] == {"id": 7}


def test_mistakes_get_a_useful_error(model):
  for bad, expect in ((call("{id"), "not valid JSON"),
                      (call("[1]"), "must be a JSON object"),
                      (call("{}", tool="nope"), "tools: part"),
                      (call("{}", server="nope"), "servers: apps"),
                      (call("schema"), "input schema")):
    s = McpSession()
    assert expect in solve(model, s, bad)[1]
    assert not s.calls


def test_tool_error_comes_with_the_schema(model):
  s = McpSession({"content": [{"type": "text", "text": "bad id"}],
                  "isError": True})
  result = solve(model, s, call("{}"))[1]
  assert result.startswith("error: bad id") and json.dumps(SCHEMA) in result


def test_server_that_starts_late_is_retried(model):
  fake, _ = solve(model, McpSession(down=2))
  assert "- part:" in fake.requests[0]["messages"][0]["content"]


def test_server_down_at_start_can_be_used_later(model):
  s = McpSession(down=len(mcptools.CONNECT_WAITS) + 1)
  fake, result = solve(model, s, call("{}"))
  assert "did not answer yet" in fake.requests[0]["messages"][0]["content"]
  assert result == "M12"


def test_binary_results_are_saved(model):
  data = base64.b64encode(b"\x89PNG").decode()
  s = McpSession({"content": [
      {"type": "image", "data": data, "mimeType": "image/png"}]})
  result = solve(model, s, call("{}"))[1]
  assert s.files["/tmp/mcp_result_1"] == b"\x89PNG"
  assert "image/png, 4 bytes, saved to /tmp/mcp_result_1" in result


def test_structured_only_result(model):
  s = McpSession({"content": [], "structuredContent": {"mass": 3}})
  assert solve(model, s, call("{}"))[1] == '{"mass": 3}'


def test_long_catalogue_drops_schemas(model, monkeypatch):
  monkeypatch.setattr(mcptools, "CATALOGUE_CHARS", 100)
  fake, _ = solve(model, McpSession(about="x" * 90))
  system = fake.requests[0]["messages"][0]["content"]
  assert "- part: xxx" in system and "input:" not in system


def test_review_keeps_the_mcp_tools(model, monkeypatch):
  monkeypatch.setattr(harness, "SELF_REVIEW", True)
  fake = model([reply("Built."), call("{}"), reply("Reviewed.")])
  s = McpSession()
  assert asyncio.run(harness.solve(s)) == "Reviewed."
  assert "Server apps:" in fake.requests[1]["messages"][0]["content"]
  assert len(s.calls) == 1
