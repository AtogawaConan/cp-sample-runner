from pathlib import Path
import re
import shutil
import subprocess
import tempfile


def _sample_number(path: Path) -> tuple[int, str]:
    match = re.search(r"(\d+)$", path.stem)
    number = int(match.group(1)) if match else 10**9
    return number, path.name


def fetch_with_oj(url: str) -> list[tuple[str, str]]:
    """online-judge-toolsで公式サンプルを取得・検証する。"""

    oj = shutil.which("oj")

    if oj is None:
        raise RuntimeError(
            "ojコマンドが見つかりません。"
            "online-judge-toolsのインストールを確認してください。"
        )

    print("[FETCHER] サンプル取得を開始します。")

    with tempfile.TemporaryDirectory(prefix="sample_judge_") as temp:
        try:
            result = subprocess.run(
                [oj, "download", url],
                cwd=temp,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=120,
            )
        except subprocess.TimeoutExpired:
            raise RuntimeError(
                "サンプル取得が120秒でタイムアウトしました。"
                "ネットワークやサイトの状態を確認してください。"
            )

        if result.returncode != 0:
            print("[FETCHER] oj download が失敗しました。")

            if result.stdout.strip():
                print("----- 標準出力 -----")
                print(result.stdout.strip())

            if result.stderr.strip():
                print("----- エラー詳細 -----")
                print(result.stderr.strip())

            raise RuntimeError(
                f"サンプル取得に失敗しました（終了コード: {result.returncode}）。"
            )

        root = Path(temp)
        test_dir = root / "test"
        search_dir = test_dir if test_dir.is_dir() else root

        input_files = sorted(
            search_dir.rglob("*.in"),
            key=_sample_number,
        )

        if not input_files:
            raise RuntimeError(
                "入力サンプル（.in）が見つかりません。"
                "この問題に公式サンプルがない可能性があります。"
            )

        samples = []

        for input_path in input_files:
            output_path = input_path.with_suffix(".out")

            if not output_path.is_file():
                raise RuntimeError(
                    f"出力サンプルがありません: {input_path.name}"
                )

            try:
                input_text = input_path.read_text(encoding="utf-8")
                output_text = output_path.read_text(encoding="utf-8")
            except OSError as error:
                raise RuntimeError(
                    f"サンプルファイルを読み込めません: {error}"
                )

            samples.append((input_text, output_text))

        if not samples:
            raise RuntimeError("有効なサンプルがありません。")

        print(f"[FETCHER] サンプル検証完了: {len(samples)}ケース")

        return samples
