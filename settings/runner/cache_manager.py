import json
import shutil
from pathlib import Path
from collections.abc import Callable

from fetchers.registry import get_sample_cache_dir


def delete_cache(
    root: Path,
    url: str,
    confirm: Callable[[], bool],
) -> str:
    """URLに対応するキャッシュを確認後に削除する。"""

    root = root.resolve()
    samples_root = (root / "settings" / "samples").resolve()
    cache_dir = get_sample_cache_dir(root, url).resolve()

    # 削除対象がキャッシュ保存領域の外に出ていないか確認
    if (
        not cache_dir.is_relative_to(samples_root)
        or cache_dir == samples_root
    ):
        raise RuntimeError("削除対象の場所が不正です。")

    # キャッシュが存在しない
    if not cache_dir.is_dir():
        return "missing"

    metadata_path = cache_dir / "metadata.json"

    # メタデータの読み込み
    try:
        metadata = json.loads(
            metadata_path.read_text(encoding="utf-8")
        )
    except (OSError, json.JSONDecodeError):
        raise RuntimeError(
            "メタデータを確認できないため削除しません。"
        )

    # メタデータの形式確認
    if not isinstance(metadata, dict):
        raise RuntimeError(
            "メタデータの形式が不正なため削除しません。"
        )

    # URLの一致確認
    if metadata.get("url") != url:
        raise RuntimeError(
            "URLが一致しないため削除しません。"
        )

    # 削除確認
    if not confirm():
        return "cancelled"

    # 削除実行
    shutil.rmtree(cache_dir)

    return "deleted"
