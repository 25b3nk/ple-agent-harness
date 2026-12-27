import os
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

# harness.py reads these at import time; the evaluator sets them for real runs.
os.environ.setdefault("MODEL_NAME", "gemini-3.8-flash")
os.environ.setdefault("OPENAI_API_KEY", "test-key-not-used")
os.environ.setdefault("OPENAI_BASE_URL", "https://fake.invalid/v1")

import pytest  # noqa: E402


@pytest.fixture
def model(monkeypatch):
  """Install a scripted fake model: model(script) -> FakeModel."""
  import harness
  from fakes import FakeModel

  async def no_sleep(_):
    return None

  monkeypatch.setattr(harness.asyncio, "sleep", no_sleep)
  # Loop tests script one final answer; the confirm and review steps have their own tests.
  monkeypatch.setattr(harness, "CONFIRM_FINISH", False)
  monkeypatch.setattr(harness, "SELF_REVIEW", False)

  def install(script):
    fake = FakeModel(script)
    monkeypatch.setattr(harness.client.chat.completions, "create", fake)
    return fake

  return install
