#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path
from urllib.parse import urlparse

TOOL_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOL_ROOT / "settings" / "runner"))


def workspace_root() -> Path:
    return Path.cwd().resolve()


def problem_url_path() -> Path:
    return workspace_root() / "problem_url.txt"


def read_url() -> str:
    path = problem_url_path()
    if not path.is_file():
        raise RuntimeError(f"URLファイルがありません: {path}\n先に prob URL を実行してください。")
    urls = [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if len(urls) != 1:
        raise RuntimeError("problem_url.txtには問題URLを1つだけ記入してください。")
    return urls[0]


def command_prob(args: list[str]) -> int:
    if len(args) != 1:
        print("使い方: prob <問題URL>")
        return 2
    url = args[0].strip()
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        print("[ERROR] 正しい http:// または https:// のURLを指定してください。")
        return 2
    path = problem_url_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(url + "\n", encoding="utf-8")
    print(f"[OK] 問題URLを登録しました: {url}")
    print(f"[INFO] 作業場所: {workspace_root()}")
    try:
        from fetchers.registry import get_fetcher_type
        if get_fetcher_type(url) == "unsupported":
            print("[INFO] 自動取得対象外のサイトです。手動ケースは runm で実行できます。")
        else:
            print("[INFO] run でサンプル取得・実行できます。")
    except RuntimeError as error:
        print(f"[INFO] サイト形式が未対応です。手動ケースを利用できます: {error}")
    return 0


def run_runner(extra: list[str], mode: str) -> int:
    import test_runner
    argv = ["test_runner", "--workspace", str(workspace_root())]
    if mode == "manual":
        argv.append("--manual")
    elif mode == "force":
        argv.append("--force")
    argv.extend(extra)
    previous = sys.argv
    try:
        sys.argv = argv
        return test_runner.main()
    finally:
        sys.argv = previous


def cache_path(url: str) -> Path:
    from fetchers.registry import get_sample_cache_dir
    return get_sample_cache_dir(workspace_root(), url)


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
    return 0


def command_listcache(_: list[str]) -> int:
    base = workspace_root() / "testcase" / "samples"
    found = 0
    if base.exists():
        for metadata_path in sorted(base.rglob("metadata.json")):
            try:
                data = json.loads(metadata_path.read_text(encoding="utf-8"))
                print(f"- {data.get('url', '(URL不明)')} [{data.get('sample_count', '?')}ケース]")
                found += 1
            except (OSError, ValueError):
                print(f"- [破損メタデータ] {metadata_path}")
    if not found:
        print("[CACHE] 保存済みサンプルはありません。")
    return 0


def command_deletecache(args: list[str]) -> int:
    url = args[0] if args else read_url()
    from cache_manager import delete_cache
    confirm = lambda: input("この問題のキャッシュを削除しますか？ [y/N]: ").strip().lower() == "y"
    result = delete_cache(workspace_root(), url, confirm)
    print({
        "missing": "[CACHE] 削除対象のキャッシュはありません。",
        "cancelled": "[CACHE] 削除をキャンセルしました。",
        "deleted": "[CACHE] キャッシュを削除しました。",
    }[result])
    return 0


def main() -> int:
    commands = {
        "prob": command_prob,
        "run": lambda args: run_runner(args, "normal"),
        "runm": lambda args: run_runner(args, "manual"),
        "runf": lambda args: run_runner(args, "force"),
        "showcache": command_showcache,
        "listcache": command_listcache,
        "deletecache": command_deletecache,
    }
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help", "help"):
        print("""使い方（competitiveprograming/atcoder で実行）:
  prob <URL>          問題URLを登録
  run [source.cpp]    practice.cpp をテスト
  runm [source.cpp]   testcase/manual のケースでテスト
  runf [source.cpp]   サンプルを強制再取得してテスト
  showcache [URL]     キャッシュ確認
  listcache           キャッシュ一覧
  deletecache [URL]   キャッシュ削除
""")
        return 0
    command, args = sys.argv[1], sys.argv[2:]
    if command not in commands:
        print(f"[ERROR] 不明なコマンド: {command}")
        return 2
    try:
        return commands[command](args)
    except (RuntimeError, OSError, ValueError) as error:
        print(f"[ERROR] {error}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
