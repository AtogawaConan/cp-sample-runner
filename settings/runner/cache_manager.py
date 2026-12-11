import json
import shutil
from pathlib import Path
from collections.abc import Callable

from fetchers.registry import get_sample_cache_dir


def delete_cache(root: Path, url: str, confirm: Callable[[], bool]) -> str:
    root = root.resolve()
    samples_root = (root / "testcase" / "samples").resolve()
    cache_dir = get_sample_cache_dir(root, url).resolve()
    if not cache_dir.is_relative_to(samples_root) or cache_dir == samples_root:
        raise RuntimeError("削除対象の場所が不正です。")
    if not cache_dir.is_dir():
        return "missing"
    try:
        metadata = json.loads((cache_dir / "metadata.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        raise RuntimeError("メタデータを確認できないため削除しません。")
    if not isinstance(metadata, dict):
        raise RuntimeError("メタデータの形式が不正なため削除しません。")
    if metadata.get("url") != url:
        raise RuntimeError("URLが一致しないため削除しません。")
    if not confirm():
        return "cancelled"
    shutil.rmtree(cache_dir)
    return "deleted"
