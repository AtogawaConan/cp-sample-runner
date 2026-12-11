from __future__ import annotations

import argparse
from contextlib import redirect_stdout
import io
import os
from pathlib import Path
import subprocess
import tempfile

from sample_fetcher import fetch_samples, load_manual_samples
from formatter import is_same_output, show_difference
from explainer import explain_compile_error, explain_runtime_error


def load_problem_url(root: Path, explicit_url: str | None) -> str:
    if explicit_url:
        return explicit_url.strip()

    path = root / "problem_url.txt"
    if not path.exists():
        raise RuntimeError(f"URLファイルがありません: {path}")

    urls = [
        line.strip()
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    if len(urls) != 1:
        raise RuntimeError(
            "problem_url.txtには問題URLを1つだけ記入してください。"
        )

    return urls[0]


def compile_cpp(source: Path, executable: Path) -> None:
    command = [
        "g++",
        "-std=gnu++20",
        "-O2",
        "-g",
        "-Wall",
        "-Wextra",
        "-Wshadow",
        "-fsanitize=address,undefined",
        "-fno-omit-frame-pointer",
        "-I", str(source.parent.parent / "my_library"),
        str(source),
        "-o",
        str(executable),
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )

    if result.returncode != 0:
        print("[COMPILE ERROR]")
        for line in explain_compile_error(result.stderr):
            print(line)
        raise RuntimeError("コンパイルに失敗しました。")



def run_one(
    executable: Path,
    sample_input: str,
    expected: str,
    timeout: float,
) -> tuple[str, str, str, int, bool]:
    env = os.environ.copy()
    env["ASAN_OPTIONS"] = "detect_leaks=0"
    env["UBSAN_OPTIONS"] = "print_stacktrace=1"

    try:
        result = subprocess.run(
            [str(executable)],
            input=sample_input,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            env=env,
        )
    except subprocess.TimeoutExpired as error:
        actual = error.stdout or ""
        if isinstance(actual, bytes):
            actual = actual.decode("utf-8", errors="replace")
        return "TLE", actual, "実行時間制限を超えました。", -1, True

    actual = result.stdout
    stderr = result.stderr

    if result.returncode != 0:
        return "RE", actual, stderr, result.returncode, False

    if is_same_output(actual, expected):
        return "AC", actual, "", 0, False

    return "WA", actual, "", 0, False


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", nargs="?", help="C++ソースファイル")
    parser.add_argument("--workspace", type=Path, required=True)
    parser.add_argument("--url", help="問題URL")
    parser.add_argument("--timeout", type=float, default=3.0)
    parser.add_argument("--manual", action="store_true")
    parser.add_argument(
        "--force",
        action="store_true",
        help="保存済みサンプルを無視して再取得する",
    )
    args = parser.parse_args()

    root = args.workspace.expanduser().resolve()
    source = (
        (root / args.source).resolve()
        if args.source
        else root / "practice.cpp"
    )

    if not source.is_file():
        print(f"[ERROR] C++ファイルが見つかりません: {source}")
        return 1

    try:
        if args.manual:
            samples = load_manual_samples(root)
        else:
            url = load_problem_url(root, args.url)
            # 通常の取得ログは隠すが、失敗時は詳細を表示する
            fetch_log = io.StringIO()
            try:
                with redirect_stdout(fetch_log):
                    samples = fetch_samples(root, url, force=args.force)
            except (RuntimeError, OSError):
                details = fetch_log.getvalue().strip()
                if details:
                    print(details)
                raise

        
        with tempfile.TemporaryDirectory(prefix="cpp_judge_") as temp:
            executable = Path(temp) / "main"
            compile_cpp(source, executable)

            results = []
            for index, (sample_input, expected) in enumerate(samples, 1):
                status, actual, stderr, returncode, timed_out = run_one(
                    executable,
                    sample_input,
                    expected,
                    args.timeout,
                )
                results.append(status)
                print(f"[{index}/{len(samples)}] {status}")

                if status == "WA":
                    show_difference(actual, expected)
                elif status in ("RE", "TLE"):
                    print("[RUNTIME ERROR]" if status == "RE" else "[TIME LIMIT EXCEEDED]")
                    _, explanations = explain_runtime_error(
                        returncode,
                        stderr,
                        timed_out,
                    )
                    for line in explanations:
                        print(line)

            passed = results.count("AC")
            print(f"\n結果: {passed}/{len(results)} AC")
            return 0 if passed == len(results) else 1

    except subprocess.TimeoutExpired:
        print("[ERROR] サンプル取得がタイムアウトしました。")
        return 1
    except (RuntimeError, OSError) as error:
        print(f"[ERROR] {error}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
