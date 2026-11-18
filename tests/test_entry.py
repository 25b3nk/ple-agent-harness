"""Tier 0: submission-shape invariants (cheap guards before any kit/eval run)."""

import pathlib
import re

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
DEV_SET = ROOT.parent / "ple-bench" / "eval" / "dev_set.yaml"
SPONSORED = {
    "gemini-4-argon", "gemini-3.8-flash", "gemini-3.1-pro-preview",
    "gemma-4-26b", "claude-opus-5-5", "gpt-oss-120b", "glm-5.2",
    "llama-4-maverick",
}


def test_required_files_exist():
  for name in ("submission.yaml", "serve.py", "harness.py", "LICENSE",
               "taskbridge.py", "requirements.txt"):
    assert (ROOT / name).is_file(), name
  assert "Apache License" in (ROOT / "LICENSE").read_text()


def test_submission_yaml_targets_a_sponsored_model():
  text = (ROOT / "submission.yaml").read_text()
  m = re.search(r"^model_api:\s*google-cloud/(\S+)\s*$", text, re.M)
  assert m, "model_api must be google-cloud/<id> for a submittable entry"
  assert m.group(1) in SPONSORED, m.group(1)
  assert re.search(r"^serve:.*\{src\}/serve\.py", text, re.M)


def test_serve_uses_harness_solve():
  import serve
  import harness
  assert serve.solve is harness.solve


def test_no_secrets_committed():
  pattern = re.compile(r"(sk-[A-Za-z0-9]{20,}|hf_[A-Za-z0-9]{20,}|AIza[0-9A-Za-z_-]{30,})")
  for path in ROOT.rglob("*"):
    if path.is_file() and ".git" not in path.parts and path.suffix in {
        ".py", ".yaml", ".yml", ".md", ".txt", ".json", ".sh", ".env"}:
      assert not pattern.search(path.read_text(errors="ignore")), path


@pytest.mark.skipif(not DEV_SET.exists(), reason="../ple-bench not cloned")
def test_harness_does_not_special_case_dev_tasks():
  """Hard-coding dev outputs disqualifies the entry; task ids in code are a red flag."""
  ids = re.findall(r"^- id: (\S+)$", DEV_SET.read_text(), re.M)
  assert len(ids) == 29
  code = "\n".join(p.read_text() for p in ROOT.glob("*.py") if p.name != "taskbridge.py")
  hits = [i for i in ids if i in code]
  assert not hits, f"dev task ids referenced in harness code: {hits}"
