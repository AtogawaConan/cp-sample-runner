import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def invoke(cwd, *args):
    return subprocess.run(
        [sys.executable, str(ROOT / "cli.py"), *args],
        cwd=cwd, text=True, capture_output=True,
    )


def test_help(tmp_path):
    result = invoke(tmp_path, "--help")
    assert result.returncode == 0
    assert "prob <URL>" in result.stdout


def test_prob_writes_workspace_url(tmp_path):
    result = invoke(tmp_path, "prob", "https://example.com/problem")
    assert result.returncode == 0
    assert (tmp_path / "problem_url.txt").read_text() == "https://example.com/problem\n"


def test_prob_rejects_invalid_url(tmp_path):
    result = invoke(tmp_path, "prob", "not-a-url")
    assert result.returncode == 2
    assert not (tmp_path / "problem_url.txt").exists()
