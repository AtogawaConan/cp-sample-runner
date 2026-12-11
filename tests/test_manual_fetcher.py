from pathlib import Path

import pytest

from fetchers.manual_fetcher import load_manual_samples


def test_load_manual_samples_from_workspace(tmp_path: Path):
    directory = tmp_path / "testcase" / "manual"
    directory.mkdir(parents=True)
    (directory / "sample-2.in").write_text("2\n", encoding="utf-8")
    (directory / "sample-2.out").write_text("4\n", encoding="utf-8")
    (directory / "sample-1.in").write_text("1\n", encoding="utf-8")
    (directory / "sample-1.out").write_text("2\n", encoding="utf-8")

    assert load_manual_samples(tmp_path) == [("1\n", "2\n"), ("2\n", "4\n")]


def test_manual_samples_without_matching_output_are_skipped(tmp_path: Path, capsys):
    directory = tmp_path / "testcase" / "manual"
    directory.mkdir(parents=True)
    (directory / "sample-1.in").write_text("1\n", encoding="utf-8")

    with pytest.raises(RuntimeError, match="手動テストケースがありません"):
        load_manual_samples(tmp_path)
    assert "対応する .out がありません" in capsys.readouterr().out


def test_manual_samples_missing_directory(tmp_path: Path):
    with pytest.raises(RuntimeError, match="手動テストケースフォルダがありません"):
        load_manual_samples(tmp_path)
