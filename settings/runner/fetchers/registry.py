from pathlib import Path
from urllib.parse import urlparse
import re

from sites.registry import SITE_REGISTRY


def _get_site_info(url: str) -> tuple[str, dict | None]:
    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise RuntimeError(
            "正しい http:// または https:// のURLを指定してください。"
        )

    host = parsed.hostname.lower()
    return host, SITE_REGISTRY.get(host)


def get_fetcher_type(url: str) -> str:
    """URLからサンプル取得方式を判定する。"""
    _, info = _get_site_info(url)

    if info is None:
        return "unsupported"

    return info["fetcher"]


def get_sample_cache_dir(root: Path, url: str) -> Path:
    """問題URLから、問題ごとのサンプル保存先を決める。"""
    _, info = _get_site_info(url)

    if info is None:
        raise RuntimeError("このサイトの保存先には対応していません。")

    problem_id = info["get_problem_id"](url)

    safe_parts = [
        re.sub(r"[^a-zA-Z0-9_-]", "_", part)
        for part in problem_id.split("/")
    ]

    return (
        root
        / "settings"
        / "samples"
        / info["site"]
        / Path(*safe_parts)
    )
