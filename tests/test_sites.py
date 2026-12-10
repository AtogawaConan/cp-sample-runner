import pytest

from sites.atcoder import parse_atcoder_url
from sites.codeforces import parse_codeforces_url
from sites.yukicoder import parse_yukicoder_url
from sites.library_checker import parse_library_checker_url


def test_atcoder_url():
    assert parse_atcoder_url(
        "https://atcoder.jp/contests/abc253/tasks/abc253_b"
    ) == ("abc253", "abc253_b")


def test_codeforces_problemset_url():
    assert parse_codeforces_url(
        "https://codeforces.com/problemset/problem/4/A"
    ) == ("4", "A")


def test_codeforces_contest_url():
    assert parse_codeforces_url(
        "https://codeforces.com/contest/4/problem/A"
    ) == ("4", "A")


def test_yukicoder_url():
    assert parse_yukicoder_url(
        "https://yukicoder.me/problems/no/1"
    ) == "1"


def test_library_checker_url():
    assert parse_library_checker_url(
        "https://judge.yosupo.jp/problem/aplusb"
    ) == "aplusb"


@pytest.mark.parametrize(
    "url",
    [
        "https://example.com/contests/abc253/tasks/abc253_b",
        "https://atcoder.jp/invalid/path",
    ],
)
def test_invalid_atcoder_url(url):
    with pytest.raises(RuntimeError):
        parse_atcoder_url(url)
