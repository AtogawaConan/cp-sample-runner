import json
from pathlib import Path

import pytest

from cache_manager import delete_cache
from fetchers.registry import get_sample_cache_dir


URL = "https://atcoder.jp/contests/abc253/tasks/abc253_b"


def create_cache(root: Path, url: str = URL) -> Path:
    cache_dir = get_sample_cache_dir(root, url)
    cache_dir.mkdir(parents=True)

    (cache_dir / "metadata.json").write_text(
        json.dumps({
            "url": url,
            "sample_count": 1,
        }),
        encoding="utf-8",
    )
    (cache_dir / "sample-1.in").write_text(
        "2 3\n--o\no--\n",
        encoding="utf-8",
    )
    (cache_dir / "sample-1.out").write_text(
        "3\n",
        encoding="utf-8",
    )

    return cache_dir


def test_delete_cache_success(tmp_path):
    cache_dir = create_cache(tmp_path)

    result = delete_cache(
        tmp_path,
        URL,
        confirm=lambda: True,
    )

    assert result == "deleted"
    assert not cache_dir.exists()


def test_delete_cache_cancelled(tmp_path):
    cache_dir = create_cache(tmp_path)

    result = delete_cache(
        tmp_path,
        URL,
        confirm=lambda: False,
    )

    assert result == "cancelled"
    assert cache_dir.is_dir()
    assert (cache_dir / "sample-1.in").is_file()


def test_delete_cache_missing(tmp_path):
    result = delete_cache(
        tmp_path,
        URL,
        confirm=lambda: True,
    )

    assert result == "missing"


def test_delete_cache_wrong_url(tmp_path):
    cache_dir = create_cache(tmp_path)

    with pytest.raises(RuntimeError, match="URLまたはメタデータ"):
        delete_cache(
            tmp_path,
            URL + "?different",
            confirm=lambda: True,
        )

    assert cache_dir.is_dir()


def test_delete_cache_missing_metadata(tmp_path):
    cache_dir = create_cache(tmp_path)
    (cache_dir / "metadata.json").unlink()

    with pytest.raises(RuntimeError, match="メタデータ"):
        delete_cache(
            tmp_path,
            URL,
            confirm=lambda: True,
        )

    assert cache_dir.is_dir()


def test_delete_cache_invalid_metadata_type(tmp_path):
    cache_dir = create_cache(tmp_path)

    (cache_dir / "metadata.json").write_text(
        "[]",
        encoding="utf-8",
    )

    with pytest.raises(RuntimeError, match="形式が不正"):
        delete_cache(
            tmp_path,
            URL,
            confirm=lambda: True,
        )

    assert cache_dir.is_dir()
