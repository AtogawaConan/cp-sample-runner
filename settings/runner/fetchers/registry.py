from pathlib import Path
from urllib.parse import urlparse
import re

from sites.registry import SITE_REGISTRY


def _get_site_info(url: str) -> tuple[str, dict | None]:
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise RuntimeError("正しい http:// または https:// のURLを指定してください。")
    host = parsed.hostname.lower()
    return host, SITE_REGISTRY.get(host)


def get_fetcher_type(url: str) -> str:
    _, info = _get_site_info(url)
    return "unsupported" if info is None else info["fetcher"]


def get_sample_cache_dir(root: Path, url: str, sample_dir: str = "testcase/samples") -> Path:
    """workspace/testcase/samples 以下に問題別キャッシュを置く。"""
    _, info = _get_site_info(url)
    if info is None:
        raise RuntimeError("このサイトの保存先には対応していません。")
    problem_id = info["get_problem_id"](url)
    safe_parts = [re.sub(r"[^a-zA-Z0-9_-]", "_", part) for part in problem_id.split("/")]
    return root / sample_dir / info["site"] / Path(*safe_parts)
