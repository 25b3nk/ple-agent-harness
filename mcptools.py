# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Gives the model the task's MCP servers: their tool list and one call tool.

The evaluator passes MCP servers only in the task message, so the model cannot
find them on its own. One generic tool takes the arguments as a JSON string:
the servers' own schemas then never have to pass a model API's schema checks.
"""

import asyncio
import base64
import json

import taskbridge

CATALOGUE_CHARS = 60_000  # over this, the prompt lists tools without schemas
CONNECT_WAITS = (2, 5, 10)  # seconds between tries: a server may start late
CONNECT_TIMEOUT_SEC = 30
CALL_TIMEOUT_SEC = 300

TOOL = {
    "type": "function",
    "function": {
        "name": "mcp_call",
        "description": (
            "Call a tool of one of the task's MCP servers and return its"
            " result (300 s limit)."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "server": {"type": "string"},
                "tool": {"type": "string"},
                "arguments": {
                    "type": "string",
                    "description": (
                        "The tool's arguments as a JSON object, e.g."
                        ' {"path": "a.txt"}. Use {} for none. Send the word'
                        " schema instead to get the tool's input schema."
                    ),
                },
            },
            "required": ["server", "tool", "arguments"],
        },
    },
}


class Servers:
  """The task's MCP servers, connected on first use."""

  def __init__(self, session):
    self.session = session
    self.clients = {}  # name -> MCPClient, not yet connected
    self.tools = {}  # name -> {tool name -> definition}, once connected
    self.files = 0  # binary results saved so far
    for n, server in enumerate(getattr(session, "mcp_servers", None) or []):
      if isinstance(server.get("url"), str):
        name = str(server.get("name") or f"server{n + 1}")
        self.clients[name] = taskbridge.MCPClient(
            session, server["url"], timeout_sec=CONNECT_TIMEOUT_SEC
        )

  def __bool__(self):
    return bool(self.clients)

  async def connect(self, name):
    """Connects to server `name` unless done, and returns its tools."""
    if name not in self.tools:
      client = self.clients[name]
      client.timeout_sec = CONNECT_TIMEOUT_SEC
      await client.initialize()
      self.tools[name] = {t["name"]: t for t in await client.list_tools()}
      client.timeout_sec = CALL_TIMEOUT_SEC
    return self.tools[name]

  async def _connect_retrying(self, name):
    for wait in (*CONNECT_WAITS, None):
      try:
        await self.connect(name)
        return
      except (taskbridge.TaskError, taskbridge.MCPError) as exc:
        await self.session.log(f"mcp {name}: {str(exc)[:200]}")
        if wait is None:
          return
        await asyncio.sleep(wait)

  async def catalogue(self):
    """Connects to every server and returns the text for the system prompt."""
    await asyncio.gather(*(self._connect_retrying(n) for n in self.clients))
    full, short = [], []
    for name in self.clients:
      head = f"\nServer {name}:"
      if name not in self.tools:
        head += " did not answer yet; call any of its tools to try again."
      full.append(head)
      short.append(head)
      for t in self.tools.get(name, {}).values():
        about = " ".join(t["description"].split())
        full.append(f"- {t['name']}: {about}\n  input: "
                    + json.dumps(t["inputSchema"], ensure_ascii=False))
        short.append(f"- {t['name']}: {about[:200]}")
    text = "\n".join(full)
    if len(text) > CATALOGUE_CHARS:
      text = "\n".join(short)[:CATALOGUE_CHARS]
    return (
        "\n\nThe task also has MCP servers. Use them only through the mcp_call"
        " tool; bash cannot find them. Their tools:" + text
    )

  async def call(self, name, tool, arguments):
    """Calls `tool` on server `name`; returns text for the model.

    Args:
      name: Server name.
      tool: Tool name on that server.
      arguments: JSON object as a string (or an object), or "schema".

    Returns:
      The result as text, or an error with what the model needs to correct it.
    """
    if name not in self.clients:
      return f"error: no MCP server {name}; servers: {', '.join(self.clients)}"
    try:
      tools = await self.connect(name)
    except (taskbridge.TaskError, taskbridge.MCPError) as exc:
      return f"error: cannot connect to {name}: {exc}"
    if tool not in tools:
      return f"error: {name} has no tool {tool}; tools: {', '.join(tools)}"
    schema = "input schema: " + json.dumps(
        tools[tool]["inputSchema"], ensure_ascii=False
    )
    if isinstance(arguments, str):
      if arguments.strip().strip('"') == "schema":
        return schema
      try:
        arguments = json.loads(arguments or "{}")
      except ValueError as exc:
        return f"error: arguments is not valid JSON ({exc})\n{schema}"
    if not isinstance(arguments, dict):
      return f"error: arguments must be a JSON object\n{schema}"
    try:
      result = await self.clients[name].call_tool(tool, arguments)
    except (taskbridge.TaskError, taskbridge.MCPError) as exc:
      return f"error: {exc}\n{schema}"
    text = await self._text(result)
    return f"error: {text}\n{schema}" if result.get("isError") else text

  async def _text(self, result):
    """Turns a `tools/call` result into text, saving binary parts to files."""
    parts = []
    content = result.get("content")
    for item in content if isinstance(content, list) else []:
      if not isinstance(item, dict):
        continue
      inner = item.get("resource")
      inner = inner if isinstance(inner, dict) else item
      data = inner.get("blob") or inner.get("data")
      if isinstance(inner.get("text"), str):
        parts.append(inner["text"])
      elif isinstance(data, str):
        self.files += 1
        path = f"/tmp/mcp_result_{self.files}"
        try:
          size = await self.session.write_file(path, base64.b64decode(data))
          kind = inner.get("mimeType") or "binary data"
          parts.append(f"[{kind}, {size} bytes, saved to {path}]")
        except (taskbridge.TaskError, ValueError) as exc:
          parts.append(f"[binary data that could not be saved: {exc}]")
      else:
        parts.append(json.dumps(item, ensure_ascii=False))
    if not parts and result.get("structuredContent") is not None:
      parts.append(json.dumps(result["structuredContent"], ensure_ascii=False))
    return "\n".join(parts) or "(empty result)"
