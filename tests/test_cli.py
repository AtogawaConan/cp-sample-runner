import subprocess
import sys
from pathlib import Path

import pytest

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
    assert (tmp_path / "problem_url.txt").read_text() == "https://example.com/problem\\n"


def test_prob_rejects_invalid_url(tmp_path):
    result = invoke(tmp_path, "prob", "not-a-url")
    assert result.returncode == 2
    assert not (tmp_path / "problem_url.txt").exists()


@pytest.mark.parametrize(("language", "source"), [
    ("csharp", "Program.cs"), ("kotlin", "Main.kt"),
    ("ruby", "main.rb"), ("swift", "main.swift"),
])
def test_init_creates_language_workspace(tmp_path, language, source):
    result = invoke(tmp_path, "init", language)
    assert result.returncode == 0
    config = (tmp_path / "cpsamplerunner.toml").read_text()
    assert f'language = "{language}"' in config
    assert f'source = "{source}"' in config
