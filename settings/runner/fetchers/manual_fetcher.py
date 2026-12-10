from pathlib import Path


def load_manual_samples(root: Path) -> list[tuple[str, str]]:
    """手動サンプルを読み込む。"""
    directory = root / "settings" / "manual_samples"

    if not directory.is_dir():
        raise RuntimeError(f"手動サンプルフォルダがありません: {directory}")

    input_files = sorted(
        directory.glob("sample-*.in"),
        key=lambda path: (
            int(path.stem.split("-")[-1])
            if path.stem.split("-")[-1].isdigit()
            else 10**9,
            path.name,
        ),
    )

    samples = []

    for input_path in input_files:
        output_path = input_path.with_suffix(".out")

        if not output_path.is_file():
            print(f"[WARNING] 出力ファイルがありません: {output_path.name}")
            continue

        samples.append((
            input_path.read_text(encoding="utf-8"),
            output_path.read_text(encoding="utf-8"),
        ))

    if not samples:
        raise RuntimeError("手動サンプルがありません。")

    return samples
