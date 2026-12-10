from .common import parse_problem_url


def parse_yukicoder_url(url: str) -> str:
    """yukicoderのURLから問題番号を取得する。"""
    parsed, parts = parse_problem_url(url)

    if parsed.hostname.lower() != "yukicoder.me":
        raise RuntimeError("yukicoderのURLではありません。")

    if len(parts) < 3 or parts[:2] != ["problems", "no"]:
        raise RuntimeError("yukicoderの問題URLを判定できません。")

    return parts[2]
