from pathlib import Path
import subprocess

import pytest

from fetchers import oj_fetcher


def test_oj_command_not_found(monkeypatch):
    monkeypatch.setattr(oj_fetcher.shutil, "which", lambda _: None)

    with pytest.raises(RuntimeError, match="ojコマンドが見つかりません"):
        oj_fetcher.fetch_with_oj("https://example.com/problem/1")


def test_download_timeout(monkeypatch):
    monkeypatch.setattr(oj_fetcher.shutil, "which", lambda _: "/fake/oj")

    def fake_run(*args, **kwargs):
        raise subprocess.TimeoutExpired(cmd="oj", timeout=120)

    monkeypatch.setattr(oj_fetcher.subprocess, "run", fake_run)

    with pytest.raises(RuntimeError, match="タイムアウト"):
        oj_fetcher.fetch_with_oj("https://example.com/problem/1")


def test_download_failure(monkeypatch):
    monkeypatch.setattr(oj_fetcher.shutil, "which", lambda _: "/fake/oj")

    def fake_run(*args, **kwargs):
        return subprocess.CompletedProcess(
            args=args,
            returncode=1,
            stdout="",
            stderr="test error",
        )

    monkeypatch.setattr(oj_fetcher.subprocess, "run", fake_run)

    with pytest.raises(RuntimeError, match="終了コード: 1"):
        oj_fetcher.fetch_with_oj("https://example.com/problem/1")


def test_no_input_samples(monkeypatch):
    monkeypatch.setattr(oj_fetcher.shutil, "which", lambda _: "/fake/oj")

    def fake_run(*args, **kwargs):
        return subprocess.CompletedProcess(
            args=args,
            returncode=0,
            stdout="",
            stderr="",
        )

    monkeypatch.setattr(oj_fetcher.subprocess, "run", fake_run)

    with pytest.raises(RuntimeError, match="入力サンプル"):
        oj_fetcher.fetch_with_oj("https://example.com/problem/1")


def test_missing_output_sample(monkeypatch):
    monkeypatch.setattr(oj_fetcher.shutil, "which", lambda _: "/fake/oj")

    def fake_run(*args, **kwargs):
        work_dir = Path(kwargs["cwd"])
        test_dir = work_dir / "test"
        test_dir.mkdir()
        (test_dir / "sample-1.in").write_text("1\n", encoding="utf-8")

        return subprocess.CompletedProcess(
            args=args,
            returncode=0,
            stdout="",
            stderr="",
        )

    monkeypatch.setattr(oj_fetcher.subprocess, "run", fake_run)

    with pytest.raises(RuntimeError, match="出力サンプルがありません"):
        oj_fetcher.fetch_with_oj("https://example.com/problem/1")
