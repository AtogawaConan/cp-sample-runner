#!/usr/bin/env python3
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import sys
from urllib.parse import urlparse

ROOT = Path(os.environ.get("ATCODER_PROJECT_ROOT", Path(__file__).resolve().parent)).resolve()
CODE_ROOT = Path(__file__).resolve().parent
RUNNER = CODE_ROOT / "settings" / "runner"
sys.path.insert(0, str(RUNNER))

def problem_url_path() -> Path:
    return ROOT / "settings" / "problem_url.txt"

def read_url() -> str:
    path = problem_url_path()
    if not path.is_file():
        raise RuntimeError(f"URLファイルがありません: {path}")
    urls = [x.strip() for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]
    if len(urls) != 1:
        raise RuntimeError("問題URLが登録されていません。先に prob URL を実行してください。")
    return urls[0]

def command_prob(args: list[str]) -> int:
    if len(args) != 1:
        print("使い方: prob <問題URL>")
        return 2
    url = args[0].strip()
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        print("[ERROR] http:// または https:// から始まるURLを指定してください。")
        return 2
    path = problem_url_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(url + "\n", encoding="utf-8")
    print(f"[OK] 問題URLを登録しました: {url}")
    try:
        from fetchers.registry import get_fetcher_type
        kind = get_fetcher_type(url)
        if kind == "unsupported":
            print("[INFO] 自動取得の対象外サイトです。手動サンプルは runm で実行できます。")
        else:
            print("[INFO] 対応サイトとして認識しました。run でサンプル取得・実行します。")
    except RuntimeError as e:
        print(f"[INFO] サイト固有のURL形式は未対応です。手動サンプルを利用できます: {e}")
    return 0

def run_runner(extra: list[str], mode: str) -> int:
    import test_runner
    argv = ["test_runner"]
    if mode == "manual":
        argv.append("--manual")
    elif mode == "force":
        argv.append("--force")
    argv.extend(extra)
    old = sys.argv
    try:
        sys.argv = argv
        return test_runner.main()
    finally:
        sys.argv = old

def cache_path(url: str) -> Path:
    from fetchers.registry import get_sample_cache_dir
    return get_sample_cache_dir(ROOT, url)

def command_showcache(args: list[str]) -> int:
    url = args[0] if args else read_url()
    directory = cache_path(url)
    if not directory.is_dir():
        print("[CACHE] 保存済みサンプルはありません。")
        return 0
    metadata = json.loads((directory / "metadata.json").read_text(encoding="utf-8"))
    print(f"URL: {metadata.get('url', '(不明)')}")
    print(f"保存先: {directory}")
    print(f"合計: {metadata.get('sample_count', '?')}ケース")
    for i in range(1, int(metadata.get("sample_count", 0)) + 1):
        print(f"  Sample {i}: sample-{i}.in / sample-{i}.out")
    return 0

def command_listcache(_: list[str]) -> int:
    base = ROOT / "settings" / "samples"
    if not base.exists():
        print("[CACHE] 保存済みサンプルはありません。")
        return 0
    found = 0
    for meta in sorted(base.rglob("metadata.json")):
        try:
            data = json.loads(meta.read_text(encoding="utf-8"))
            print(f"- {data.get('url', '(URL不明)')}  [{data.get('sample_count', '?')}ケース]")
            found += 1
        except (OSError, ValueError):
            print(f"- [破損メタデータ] {meta}")
    if not found:
        print("[CACHE] 保存済みサンプルはありません。")
    return 0

def command_deletecache(args: list[str]) -> int:
    url = args[0] if args else read_url()
    from cache_manager import delete_cache
    def confirm() -> bool:
        answer = input(f"この問題のキャッシュを削除しますか？ [y/N]: ").strip().lower()
        return answer == "y"
    result = delete_cache(ROOT, url, confirm)
    messages = {
        "missing": "[CACHE] 削除対象のキャッシュはありません。",
        "cancelled": "[CACHE] 削除をキャンセルしました。",
        "deleted": "[CACHE] キャッシュを削除しました。",
    }
    print(messages[result])
    return 0

def main() -> int:
    if len(sys.argv) < 2:
        print("AtCoder Sample Runner")
        print("コマンド: prob URL | run [source] | runm [source] | runf [source]")
        print("          showcache [URL] | listcache | deletecache [URL]")
        return 0
    command, args = sys.argv[1], sys.argv[2:]
    try:
        if command == "prob":
            return command_prob(args)
        if command == "run":
            return run_runner(args, "normal")
        if command == "runm":
            return run_runner(args, "manual")
        if command == "runf":
            return run_runner(args, "force")
        if command == "showcache":
            return command_showcache(args)
        if command == "listcache":
            return command_listcache(args)
        if command == "deletecache":
            return command_deletecache(args)
        if command in ("-h", "--help", "help"):
            return main_help()
        print(f"[ERROR] 不明なコマンド: {command}")
        return 2
    except (RuntimeError, OSError, ValueError) as e:
        print(f"[ERROR] {e}")
        return 1

def main_help() -> int:
    print("""使い方:
  prob <URL>          問題URLを登録
  run [source.cpp]    登録URLのサンプルを取得して実行
  runm [source.cpp]   手動サンプルで実行
  runf [source.cpp]   サンプルを強制再取得して実行
  showcache [URL]     キャッシュ内容を確認
  listcache           全キャッシュを一覧表示
  deletecache [URL]   キャッシュを確認して削除
""")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
