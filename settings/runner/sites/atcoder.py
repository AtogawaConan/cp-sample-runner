from .common import parse_problem_url


def parse_atcoder_url(url: str) -> tuple[str, str]:
    """AtCoderのURLからコンテストIDと問題IDを取得する。"""
    parsed, parts = parse_problem_url(url)

    if parsed.hostname.lower() != "atcoder.jp":
        raise RuntimeError("AtCoderのURLではありません。")

    if len(parts) < 4 or parts[0] != "contests" or parts[2] != "tasks":
        raise RuntimeError("AtCoderの問題URLを判定できません。")

    return parts[1], parts[3]
