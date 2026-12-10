from urllib.parse import urlparse


def parse_problem_url(url: str):
    """URLの基本形式を検証して解析する。"""
    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise RuntimeError(
            "正しい http:// または https:// のURLを指定してください。"
        )

    return parsed, [
        part for part in parsed.path.split("/") if part
    ]
