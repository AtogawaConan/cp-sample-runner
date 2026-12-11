from pathlib import Path


def load_manual_samples(root: Path) -> list[tuple[str, str]]:
    """workspace/testcase/manual の入力・期待出力ペアを読む。"""
    directory = root / "testcase" / "manual"
    if not directory.is_dir():
        raise RuntimeError(f"手動テストケースフォルダがありません: {directory}")

    def sort_key(path: Path):
        suffix = path.stem.removeprefix("sample-")
        return (int(suffix) if suffix.isdigit() else 10**9, path.name)

    samples = []
    for input_path in sorted(directory.glob("sample-*.in"), key=sort_key):
        output_path = input_path.with_suffix(".out")
        if not output_path.is_file():
            print(f"[WARNING] 対応する .out がありません: {output_path.name}")
            continue
        samples.append((
            input_path.read_text(encoding="utf-8"),
            output_path.read_text(encoding="utf-8"),
        ))
    if not samples:
        raise RuntimeError(f"手動テストケースがありません: {directory}")
    return samples
