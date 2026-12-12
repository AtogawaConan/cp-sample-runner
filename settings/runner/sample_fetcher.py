from __future__ import annotations

import json
from pathlib import Path
import shutil
import tempfile

from fetchers.registry import get_fetcher_type, get_sample_cache_dir
from fetchers.oj_fetcher import fetch_with_oj
from fetchers.manual_fetcher import load_manual_samples


def _read_cached_samples(
    cache_dir: Path,
    url: str,
) -> list[tuple[str, str]] | None:
    """保存済みサンプルを読み込む。キャッシュがなければNone。"""
    if not cache_dir.exists():
        return None

    metadata_path = cache_dir / "metadata.json"

    if not metadata_path.is_file():
        raise RuntimeError(
            f"キャッシュのメタデータがありません: {metadata_path}"
        )

    try:
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        raise RuntimeError("キャッシュのメタデータを読み込めません。")

    if not isinstance(metadata, dict):
        raise RuntimeError("キャッシュのメタデータ形式が不正です。")

    if metadata.get("url") != url:
        raise RuntimeError(
            "保存先に別のURLのサンプルがあります。"
            "誤使用を防ぐため処理を中止しました。"
        )

    count = metadata.get("sample_count")

    if not isinstance(count, int) or count <= 0:
        raise RuntimeError("キャッシュのサンプル数が不正です。")

    samples = []

    for index in range(1, count + 1):
        input_path = cache_dir / f"sample-{index}.in"
        output_path = cache_dir / f"sample-{index}.out"

        if not input_path.is_file() or not output_path.is_file():
            raise RuntimeError(
                f"キャッシュのサンプル{index}が不足しています。"
            )

        try:
            input_text = input_path.read_text(encoding="utf-8")
            output_text = output_path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            raise RuntimeError(
                f"キャッシュのサンプル{index}を読み込めません: {error}"
            ) from error

        samples.append((input_text, output_text))

    return samples


def _save_samples(
    cache_dir: Path,
    url: str,
    samples: list[tuple[str, str]],
    force: bool = False,
) -> None:
    """サンプルを一時フォルダに保存してから確定する。"""
    if not samples:
        raise RuntimeError("保存するサンプルがありません。")

    cache_dir.parent.mkdir(parents=True, exist_ok=True)

    temp_dir = Path(tempfile.mkdtemp(
        prefix=".sample_cache_",
        dir=cache_dir.parent,
    ))
    backup_dir = None

    try:
        for index, (input_text, output_text) in enumerate(samples, 1):
            (temp_dir / f"sample-{index}.in").write_text(
                input_text, encoding="utf-8"
            )
            (temp_dir / f"sample-{index}.out").write_text(
                output_text, encoding="utf-8"
            )

        metadata = {
            "url": url,
            "sample_count": len(samples),
        }

        (temp_dir / "metadata.json").write_text(
            json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

        if cache_dir.exists():
            if not force:
                raise RuntimeError(
                    f"保存先が既に存在します: {cache_dir}"
                )

            backup_dir = Path(tempfile.mkdtemp(
                prefix=".sample_cache_backup_",
                dir=cache_dir.parent,
            ))
            backup_dir.rmdir()
            cache_dir.rename(backup_dir)

        try:
            temp_dir.rename(cache_dir)
        except Exception:
            if backup_dir is not None and backup_dir.exists():
                backup_dir.rename(cache_dir)
            raise

        if backup_dir is not None:
            shutil.rmtree(backup_dir)

    except Exception:
        if temp_dir.exists():
            shutil.rmtree(temp_dir, ignore_errors=True)
        raise


def fetch_samples(
    root: Path,
    url: str,
    force: bool = False,
    sample_dir: str = "testcase/samples",
) -> list[tuple[str, str]]:
    """保存済みサンプルを優先し、必要なら再取得する。"""
    fetcher_type = get_fetcher_type(url)

    if fetcher_type != "oj":
        raise RuntimeError(
            "このサイトはまだ自動サンプル取得に対応していません。\n"
            "手動サンプルを用意して runm で実行してください。"
        )

    root = root.resolve()
    cache_dir = get_sample_cache_dir(root, url, sample_dir)

    if not force:
        cached_samples = _read_cached_samples(cache_dir, url)

        if cached_samples is not None:
            print(f"[CACHE] 保存済みサンプルを使用: {cache_dir}")
            print(f"[CACHE] {len(cached_samples)}ケース")
            return cached_samples
    else:
        print("[CACHE] 強制再取得モード")

    print("[FETCHER] online-judge-toolsで取得します。")
    samples = fetch_with_oj(url)

    _save_samples(cache_dir, url, samples, force=force)

    print(f"[CACHE] サンプルを保存しました: {cache_dir}")

    return samples
