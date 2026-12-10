from .common import parse_problem_url


def parse_library_checker_url(url: str) -> str:
    """Library CheckerのURLから問題IDを取得する。"""
    parsed, parts = parse_problem_url(url)

    if parsed.hostname.lower() != "judge.yosupo.jp":
        raise RuntimeError("Library CheckerのURLではありません。")

    if len(parts) < 2 or parts[0] != "problem":
        raise RuntimeError("Library Checkerの問題URLを判定できません。")

    return parts[1]
