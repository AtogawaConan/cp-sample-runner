from .common import parse_problem_url


def parse_codeforces_url(url: str) -> tuple[str, str]:
    """CodeforcesのURLからコンテストIDと問題番号を取得する。"""
    parsed, parts = parse_problem_url(url)

    if parsed.hostname.lower() != "codeforces.com":
        raise RuntimeError("CodeforcesのURLではありません。")

    if len(parts) >= 4 and parts[:2] == ["problemset", "problem"]:
        contest_id, index = parts[2], parts[3]

    elif len(parts) >= 4 and parts[0] == "contest" and parts[2] == "problem":
        contest_id, index = parts[1], parts[3]

    else:
        raise RuntimeError("Codeforcesの問題URLを判定できません。")

    return contest_id, index
