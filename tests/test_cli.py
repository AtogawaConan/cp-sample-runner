import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def invoke(*args):
    env = os.environ.copy()
    env["ATCODER_PROJECT_ROOT"] = str(ROOT)
    return subprocess.run(
        [sys.executable, str(ROOT / "cli.py"), *args],
        text=True, capture_output=True, env=env,
    )

def test_help():
    result = invoke("--help")
    assert result.returncode == 0
    assert "prob <URL>" in result.stdout

def test_prob_accepts_http_url(tmp_path):
    # Exercise the actual CLI against an isolated project root.
    env = os.environ.copy()
    env["ATCODER_PROJECT_ROOT"] = str(tmp_path)
    result = subprocess.run(
        [sys.executable, str(ROOT / "cli.py"), "prob",
         "https://example.com/problem"],
        text=True, capture_output=True, env=env,
    )
    assert result.returncode == 0
    assert (tmp_path / "settings/problem_url.txt").read_text() == "https://example.com/problem\n"

def test_prob_rejects_invalid_url(tmp_path):
    env = os.environ.copy()
    env["ATCODER_PROJECT_ROOT"] = str(tmp_path)
    result = subprocess.run(
        [sys.executable, str(ROOT / "cli.py"), "prob", "not-a-url"],
        text=True, capture_output=True, env=env,
    )
    assert result.returncode == 2
