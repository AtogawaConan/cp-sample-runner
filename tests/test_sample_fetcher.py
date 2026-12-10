import json

import pytest

from sample_fetcher import _read_cached_samples, _save_samples


URL = "https://atcoder.jp/contests/abc253/tasks/abc253_b"


def make_cache(cache_dir, url=URL, samples=None):
    if samples is None:
        samples = [("input1\n", "output1\n")]

    cache_dir.mkdir(parents=True)

    metadata = {
        "url": url,
        "sample_count": len(samples),
    }

    (cache_dir / "metadata.json").write_text(
        json.dumps(metadata),
        encoding="utf-8",
    )

    for i, (input_text, output_text) in enumerate(samples, 1):
        (cache_dir / f"sample-{i}.in").write_text(
            input_text, encoding="utf-8"
        )
        (cache_dir / f"sample-{i}.out").write_text(
            output_text, encoding="utf-8"
        )


def test_read_cache_success(tmp_path):
    cache_dir = tmp_path / "cache"
    samples = [("1\n", "2\n"), ("3\n", "4\n")]

    make_cache(cache_dir, samples=samples)

    assert _read_cached_samples(cache_dir, URL) == samples


def test_read_cache_missing_directory(tmp_path):
    cache_dir = tmp_path / "missing"

    assert _read_cached_samples(cache_dir, URL) is None


def test_read_cache_wrong_url(tmp_path):
    cache_dir = tmp_path / "cache"
    make_cache(cache_dir, url="https://example.com/")

    with pytest.raises(RuntimeError, match="別のURL"):
        _read_cached_samples(cache_dir, URL)


def test_read_cache_missing_sample(tmp_path):
    cache_dir = tmp_path / "cache"
    make_cache(cache_dir)
    (cache_dir / "sample-1.out").unlink()

    with pytest.raises(RuntimeError, match="不足しています"):
        _read_cached_samples(cache_dir, URL)


def test_read_cache_invalid_count(tmp_path):
    cache_dir = tmp_path / "cache"
    cache_dir.mkdir()

    (cache_dir / "metadata.json").write_text(
        json.dumps({"url": URL, "sample_count": 0}),
        encoding="utf-8",
    )

    with pytest.raises(RuntimeError, match="サンプル数が不正"):
        _read_cached_samples(cache_dir, URL)


def test_save_cache_success(tmp_path):
    cache_dir = tmp_path / "cache"
    samples = [("1\n", "2\n"), ("3\n", "4\n")]

    _save_samples(cache_dir, URL, samples)

    assert _read_cached_samples(cache_dir, URL) == samples


def test_save_cache_refuses_overwrite(tmp_path):
    cache_dir = tmp_path / "cache"
    make_cache(cache_dir)

    with pytest.raises(RuntimeError, match="既に存在します"):
        _save_samples(cache_dir, URL, [("new\n", "new\n")])


def test_save_cache_force_replaces_old_cache(tmp_path):
    cache_dir = tmp_path / "cache"
    make_cache(cache_dir)

    new_samples = [("new input\n", "new output\n")]

    _save_samples(cache_dir, URL, new_samples, force=True)

    assert _read_cached_samples(cache_dir, URL) == new_samples


def test_read_cache_missing_metadata(tmp_path):
    cache_dir = tmp_path / "cache"
    cache_dir.mkdir()

    with pytest.raises(RuntimeError, match="メタデータがありません"):
        _read_cached_samples(cache_dir, URL)


def test_read_cache_invalid_json(tmp_path):
    cache_dir = tmp_path / "cache"
    cache_dir.mkdir()

    (cache_dir / "metadata.json").write_text(
        "{invalid json",
        encoding="utf-8",
    )

    with pytest.raises(RuntimeError, match="メタデータを読み込めません"):
        _read_cached_samples(cache_dir, URL)


def test_read_cache_unreadable_sample(tmp_path, monkeypatch):
    cache_dir = tmp_path / "cache"
    make_cache(cache_dir)

    original_read_text = type(cache_dir).read_text

    def fake_read_text(path, *args, **kwargs):
        if path.name == "sample-1.in":
            raise OSError("test read error")
        return original_read_text(path, *args, **kwargs)

    monkeypatch.setattr(type(cache_dir), "read_text", fake_read_text)

    with pytest.raises(RuntimeError, match="読み込めません"):
        _read_cached_samples(cache_dir, URL)


def test_save_cache_rejects_empty_samples(tmp_path):
    cache_dir = tmp_path / "cache"

    with pytest.raises(RuntimeError, match="保存するサンプルがありません"):
        _save_samples(cache_dir, URL, [])

    assert not cache_dir.exists()


def test_read_cache_invalid_metadata_type(tmp_path):
    cache_dir = tmp_path / "cache"
    cache_dir.mkdir()

    (cache_dir / "metadata.json").write_text(
        "[]",
        encoding="utf-8",
    )

    with pytest.raises(RuntimeError, match="メタデータ形式が不正"):
        _read_cached_samples(cache_dir, URL)


def test_save_cache_cleans_temp_dir_on_failure(tmp_path, monkeypatch):
    cache_dir = tmp_path / "cache"
    original_write_text = type(cache_dir).write_text

    def fake_write_text(path, *args, **kwargs):
        if path.name == "sample-1.in":
            raise OSError("test write error")
        return original_write_text(path, *args, **kwargs)

    monkeypatch.setattr(type(cache_dir), "write_text", fake_write_text)

    with pytest.raises(OSError, match="test write error"):
        _save_samples(cache_dir, URL, [("input\n", "output\n")])

    assert not cache_dir.exists()
    assert list(tmp_path.glob(".sample_cache_*")) == []


def test_force_save_restores_old_cache_on_rename_failure(
    tmp_path, monkeypatch
):
    import sample_fetcher

    cache_dir = tmp_path / "cache"
    old_samples = [("old input\n", "old output\n")]
    new_samples = [("new input\n", "new output\n")]

    make_cache(cache_dir, samples=old_samples)

    original_rename = type(cache_dir).rename

    def fake_rename(path, target):
        if (
            path.name.startswith(".sample_cache_")
            and not path.name.startswith(".sample_cache_backup_")
            and target == cache_dir
        ):
            raise OSError("test rename error")
        return original_rename(path, target)

    monkeypatch.setattr(type(cache_dir), "rename", fake_rename)

    with pytest.raises(OSError, match="test rename error"):
        _save_samples(cache_dir, URL, new_samples, force=True)

    assert _read_cached_samples(cache_dir, URL) == old_samples
    assert list(tmp_path.glob(".sample_cache_backup_*")) == []
    assert list(tmp_path.glob(".sample_cache_*")) == []
