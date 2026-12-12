from pathlib import Path


def load_manual_samples(root: Path, directory: str = "testcase/manual") -> list[tuple[str, str]]:
    """設定された手動テストケースフォルダーの入力・期待出力ペアを読む。"""
    case_dir = (root / directory).resolve()
    if not case_dir.is_relative_to(root.resolve()):
        raise RuntimeError("手動テストケースの場所は作業フォルダー内に指定してください。")
    if not case_dir.is_dir():
        raise RuntimeError(f"手動テストケースフォルダがありません: {case_dir}")

    def sort_key(path: Path):
        suffix = path.stem.removeprefix("sample-")
        return (int(suffix) if suffix.isdigit() else 10**9, path.name)

    samples = []
    for input_path in sorted(case_dir.glob("*.in"), key=sort_key):
        output_path = input_path.with_suffix(".out")
        if not output_path.is_file():
            print(f"[WARNING] 対応する .out がありません: {output_path.name}")
            continue
        samples.append((
            input_path.read_text(encoding="utf-8"),
            output_path.read_text(encoding="utf-8"),
        ))
    if not samples:
        raise RuntimeError(f"手動テストケースがありません: {case_dir}")
    return samples
