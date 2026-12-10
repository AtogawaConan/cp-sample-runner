def normalize_lines(text: str) -> list[str]:
    """末尾の改行だけを無視して比較する。"""
    return text.rstrip("\r\n").splitlines()


def is_same_output(actual: str, expected: str) -> bool:
    return normalize_lines(actual) == normalize_lines(expected)


def show_difference(actual: str, expected: str) -> None:
    """元の改行を維持して表示する。"""
    print("  実際:")
    print(actual.rstrip("\r\n") if actual.rstrip("\r\n") else "(空)")

    print("  期待:")
    print(expected.rstrip("\r\n") if expected.rstrip("\r\n") else "(空)")
