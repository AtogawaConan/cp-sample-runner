from .atcoder import parse_atcoder_url
from .codeforces import parse_codeforces_url
from .yukicoder import parse_yukicoder_url
from .library_checker import parse_library_checker_url


def _atcoder_id(url: str) -> str:
    contest_id, task_id = parse_atcoder_url(url)
    return f"{contest_id}/{task_id}"


def _codeforces_id(url: str) -> str:
    contest_id, index = parse_codeforces_url(url)
    return f"{contest_id}_{index}"


def _yukicoder_id(url: str) -> str:
    return f"no_{parse_yukicoder_url(url)}"


def _library_checker_id(url: str) -> str:
    return parse_library_checker_url(url)


SITE_REGISTRY = {
    "atcoder.jp": {
        "site": "atcoder",
        "fetcher": "oj",
        "get_problem_id": _atcoder_id,
    },
    "codeforces.com": {
        "site": "codeforces",
        "fetcher": "oj",
        "get_problem_id": _codeforces_id,
    },
    "yukicoder.me": {
        "site": "yukicoder",
        "fetcher": "oj",
        "get_problem_id": _yukicoder_id,
    },
    "judge.yosupo.jp": {
        "site": "library_checker",
        "fetcher": "oj",
        "get_problem_id": _library_checker_id,
    },
}
