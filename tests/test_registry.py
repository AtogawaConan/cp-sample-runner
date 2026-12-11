from pathlib import Path

import pytest

from fetchers.registry import (
    get_fetcher_type,
    get_sample_cache_dir,
)


ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize(
    "url",
    [
        "https://atcoder.jp/contests/abc253/tasks/abc253_b",
        "https://codeforces.com/problemset/problem/4/A",
        "https://yukicoder.me/problems/no/1",
        "https://judge.yosupo.jp/problem/aplusb",
    ],
)
def test_supported_sites_use_oj(url):
    assert get_fetcher_type(url) == "oj"


def test_unsupported_site():
    assert get_fetcher_type("https://example.com/problem/123") == "unsupported"


@pytest.mark.parametrize(
    ("url", "expected_parts"),
    [
        (
            "https://atcoder.jp/contests/abc253/tasks/abc253_b",
            ("atcoder", "abc253", "abc253_b"),
        ),
        (
            "https://codeforces.com/problemset/problem/4/A",
            ("codeforces", "4_A"),
        ),
        (
            "https://yukicoder.me/problems/no/1",
            ("yukicoder", "no_1"),
        ),
        (
            "https://judge.yosupo.jp/problem/aplusb",
            ("library_checker", "aplusb"),
        ),
    ],
)
def test_cache_directory(url, expected_parts):
    cache_dir = get_sample_cache_dir(ROOT, url)
    relative_parts = cache_dir.relative_to(ROOT / "testcase" / "samples").parts

    assert relative_parts == expected_parts


@pytest.mark.parametrize(
    "url",
    [
        "",
        "not-a-url",
        "ftp://atcoder.jp/contests/abc253/tasks/abc253_b",
        "https:///contests/abc253/tasks/abc253_b",
    ],
)
def test_invalid_url(url):
    with pytest.raises(RuntimeError):
        get_fetcher_type(url)
