"""Tier 0: view_image, and what happens to images when a request is too big or refused."""

import asyncio
import base64

import pytest

import harness
from fakes import FakeSession, api_error, reply

PNG = b"\x89PNG\r\n\x1a\n" + b"p" * 20
JPEG = b"\xff\xd8\xff" + b"j" * 20
WEBP = b"RIFF\x00\x00\x00\x00WEBP" + b"w" * 20


def run(coro):
  return asyncio.run(coro)


def view(*paths):
  return reply(tool_calls=[("view_image", {"path": p}) for p in paths])


def images(request):
  """The data URLs of all images in a recorded request, oldest first."""
  return [p["image_url"]["url"] for m in request["messages"]
          if isinstance(m.get("content"), list)
          for p in m["content"] if p["type"] == "image_url"]


@pytest.mark.parametrize("data,kind", [(PNG, "png"), (JPEG, "jpeg"), (WEBP, "webp")])
def test_image_reaches_the_model(model, data, kind):
  fake = model([view("/tmp/a.png"), reply("done")])
  run(harness.solve(FakeSession(files={"/tmp/a.png": data})))
  prefix, encoded = images(fake.requests[1])[0].split(",")
  assert prefix == f"data:image/{kind};base64"  # from the bytes, not the name
  assert base64.b64decode(encoded) == data


def test_images_follow_all_tool_results(model):
  fake = model([reply(tool_calls=[("view_image", {"path": "/a"}),
                                  ("bash", {"command": "ls"}),
                                  ("view_image", {"path": "/b"})]),
                reply("done")])
  run(harness.solve(FakeSession(files={"/a": PNG, "/b": JPEG}, clock=[3600])))
  msgs = fake.requests[1]["messages"][-4:]
  assert [m["role"] for m in msgs] == ["tool", "tool", "tool", "user"]
  assert msgs[2]["content"].endswith("[60 minutes left]")
  assert [p.get("text") for p in msgs[3]["content"]] == ["/a:", None, "/b:", None]


@pytest.mark.parametrize("files,expect", [
    ({"/x": b"%PDF-1.7"}, "convert it first"),
    ({"/x": PNG + b"0" * harness.IMAGE_BYTES}, "over the"),
    ({}, "no such file"),
])
def test_unusable_files_are_reported(model, files, expect):
  fake = model([view("/x"), reply("done")])
  run(harness.solve(FakeSession(files=files)))
  last = fake.requests[1]["messages"][-1]
  assert last["role"] == "tool" and expect in last["content"]


def test_off_switch(model, monkeypatch):
  monkeypatch.setattr(harness, "VIEW_IMAGE", False)
  fake = model([view("/a"), reply("done")])
  run(harness.solve(FakeSession(files={"/a": PNG})))
  assert "view_image" not in str(fake.requests[0])
  assert "no tool named view_image" in fake.requests[1]["messages"][-1]["content"]


def test_cap_drops_the_oldest_images(model, monkeypatch):
  size = len(harness.image_part("/a", PNG)["image_url"]["url"])
  monkeypatch.setattr(harness, "IMAGES_TOTAL", 3 * size)
  files = {f"/{i}": PNG[:-1] + str(i).encode() for i in range(4)}
  fake = model([*(view(p) for p in files), reply("done")])
  s = FakeSession(files=files)
  run(harness.solve(s))
  assert len(images(fake.requests[3])) == 3  # at the cap: untouched
  left = images(fake.requests[4])  # over it: down to half, newest kept
  assert [base64.b64decode(u.split(",")[1]) for u in left] == [files["/3"]]
  assert any("image cap" in line for line in s.logs)


@pytest.mark.parametrize("error", [
    api_error(400, "Unable to process input image"),
    api_error(413, "request too large"),
])
def test_refused_image_does_not_end_the_task(model, error):
  fake = model([view("/a"), error, reply("done")])
  assert run(harness.solve(FakeSession(files={"/a": PNG}))) == "done"
  assert images(fake.requests[1]) and not images(fake.requests[2])
  assert "refused" in str(fake.requests[2]["messages"][-1])


def test_second_refusal_without_images_raises(model):
  model([view("/a"), api_error(400, "bad"), api_error(400, "bad")])
  with pytest.raises(harness.openai.BadRequestError):
    run(harness.solve(FakeSession(files={"/a": PNG})))


def test_context_full_drops_older_images(model):
  fake = model([view("/a"), view("/b"),
                api_error(400, "prompt is too long"), reply("done")])
  run(harness.solve(FakeSession(files={"/a": PNG, "/b": JPEG})))
  assert [u[:15] for u in images(fake.requests[3])] == ["data:image/jpeg"]


def test_claude_cache_mark_goes_on_the_last_part(monkeypatch):
  monkeypatch.setattr(harness, "CACHE_MARK", True)
  part = harness.image_part("/a", PNG)
  messages = [{"role": "system", "content": "s"},
              {"role": "user", "content": [{"type": "text", "text": "/a:"}, part]}]
  out = harness.marked(messages)
  assert "cache_control" in out[1]["content"][-1]
  assert "cache_control" not in out[1] and "cache_control" not in part
