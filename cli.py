#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path
from urllib.parse import urlparse

TOOL_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOL_ROOT / "settings" / "runner"))


def root() -> Path:
    return Path.cwd().resolve()


def command_init(args: list[str]) -> int:
    language = args[0] if args else "cpp"
    names = ("c", "cpp", "python", "javascript", "java", "rust", "go",
             "csharp", "kotlin", "ruby", "swift", "auto")
    if language not in names:
        print(f"対応言語: {', '.join(names)}")
        return 2
    path = root() / "cpsamplerunner.toml"
    if path.exists():
        print(f"[ERROR] 設定ファイルが既にあります: {path}")
        return 1
    source = {
        "c": "main.c", "cpp": "main.cpp", "python": "main.py",
        "javascript": "main.js", "java": "Main.java", "rust": "main.rs",
        "go": "main.go", "csharp": "Program.cs", "kotlin": "Main.kt",
        "ruby": "main.rb", "swift": "main.swift", "auto": "main.cpp",
    }[language]
    path.write_text(
        f'# CP Sample Runner configuration\\n[runner]\\nlanguage = "{language}"\\n'
        f'source = "{source}"\\nmanual_dir = "testcase/manual"\\nlibrary_dirs = []\\n',
        encoding="utf-8",
    )
    print(f"[OK] 設定ファイルを作成しました: {path}")
    print("source / manual_dir / library_dirs を自分の構成に合わせて編集してください。")
    return 0


def command_prob(args: list[str]) -> int:
    if len(args) != 1:
        print("使い方: cp-runner prob <問題URL>")
        return 2
    url = args[0].strip()
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        print("[ERROR] 正しい http:// または https:// のURLを指定してください。")
        return 2
    (root() / "problem_url.txt").write_text(url + "\\n", encoding="utf-8")
    print(f"[OK] 問題URLを登録しました: {url}")
    return 0


def run_runner(extra: list[str], mode: str) -> int:
    import test_runner
    argv = ["test_runner", "--workspace", str(root())]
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


def main() -> int:
    commands = {
        "init": command_init,
        "prob": command_prob,
        "run": lambda args: run_runner(args, "normal"),
        "runm": lambda args: run_runner(args, "manual"),
        "runf": lambda args: run_runner(args, "force"),
    }
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help", "help"):
        print("""CP Sample Runner
  cp-runner init [c|cpp|python|javascript|java|rust|go|csharp|kotlin|ruby|swift|auto]
  cp-runner prob <URL>
  cp-runner run [source]
  cp-runner runm [source]
  cp-runner runf [source]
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
