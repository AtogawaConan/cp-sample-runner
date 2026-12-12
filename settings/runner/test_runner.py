from __future__ import annotations

import argparse
from pathlib import Path
import tempfile
import tomllib

from sample_fetcher import fetch_samples
from fetchers.manual_fetcher import load_manual_samples
from formatter import is_same_output, show_difference
from language_runner import detect_language, build_program, run_program


def load_problem_url(root: Path, explicit_url: str | None) -> str:
    if explicit_url:
        return explicit_url.strip()
    path = root / "problem_url.txt"
    if not path.exists():
        raise RuntimeError(f"URLファイルがありません: {path}")
    urls = [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if len(urls) != 1:
        raise RuntimeError("problem_url.txtには問題URLを1つだけ記入してください。")
    return urls[0]


def load_config(root: Path) -> dict:
    path = root / "cpsamplerunner.toml"
    if not path.is_file():
        return {}
    try:
        with path.open("rb") as file:
            return tomllib.load(file)
    except (OSError, tomllib.TOMLDecodeError) as error:
        raise RuntimeError(f"設定ファイルを読み込めません: {error}") from error


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", nargs="?", help="ソースファイル")
    parser.add_argument("--workspace", type=Path, required=True)
    parser.add_argument("--url")
    parser.add_argument("--timeout", type=float, default=3.0)
    parser.add_argument("--manual", action="store_true")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    root = args.workspace.expanduser().resolve()
    config = load_config(root)
    runner = config.get("runner", {})
    source_value = args.source or runner.get("source", "practice.cpp")
    source = (root / source_value).resolve()
    if not source.is_relative_to(root):
        print("[ERROR] ソースファイルは作業フォルダー内に指定してください。")
        return 1

    language_setting = runner.get("language", "auto")
    manual_dir = runner.get("manual_dir", "testcase/manual")
    library_dirs = runner.get("library_dirs", [])

    if not source.is_file():
        print(f"[ERROR] ソースファイルが見つかりません: {source}")
        return 1

    try:
        language = detect_language(source, language_setting)
        samples = load_manual_samples(root, manual_dir) if args.manual else fetch_samples(
            root, load_problem_url(root, args.url), force=args.force,
            sample_dir=runner.get("sample_dir", "testcase/samples")
        )
        with tempfile.TemporaryDirectory(prefix="cp_sample_runner_") as temp:
            command = build_program(language, source, Path(temp), root, library_dirs)
            results = []
            for index, (sample_input, expected) in enumerate(samples, 1):
                actual, stderr, returncode, timed_out = run_program(command, sample_input, args.timeout)
                if timed_out:
                    status = "TLE"
                elif returncode != 0:
                    status = "RE"
                elif is_same_output(actual, expected):
                    status = "AC"
                else:
                    status = "WA"
                results.append(status)
                print(f"[{index}/{len(samples)}] {status}")
                if status == "WA":
                    show_difference(actual, expected)
                elif status in ("RE", "TLE"):
                    if stderr.strip():
                        print(stderr.rstrip())
                    elif status == "RE":
                        print(f"終了コード: {returncode}")
            passed = results.count("AC")
            print(f"\n結果: {passed}/{len(results)} AC")
            return 0 if passed == len(results) else 1
    except (RuntimeError, OSError, ValueError) as error:
        print(f"[ERROR] {error}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
