import re


def explain_compile_error(stderr: str) -> list[str]:
    lines: list[str] = []
    locs = re.findall(r"([^:\s]+):(\d+):(\d+):\s*error:\s*(.+)", stderr)
    for path, line, col, msg in locs[:8]:
        lines.append(f"[{path}:{line}行目:{col}列目] {msg}")

    hints: list[str] = []
    if "was not declared in this scope" in stderr:
        hints.append(
            "未宣言の識別子があります。必要なヘッダ（<vector>, <algorithm>, <string>, <cmath>, <array> 等）の "
            "`#include` 忘れや、変数名・関数名のスペルミスを確認してください。"
        )
    if "no match for" in stderr or "invalid operands to binary" in stderr:
        hints.append(
            "型や演算子が一致していません。`int` と `long long` の混在や、コンテナ・イテレータの扱いを確認してください。"
        )
    if any(tok in stderr for tok in ("expected ';'", "expected ','", "expected ')'", "expected '}'")):
        hints.append(
            "セミコロン `;` や括弧 `() {}` の抜け・対応ズレがあります。エラー行の直前行も確認してください。"
        )
    if "narrowing conversion" in stderr:
        hints.append(
            "情報落ちし得る型変換（縮小変換）があります。型サイズやキャストを見直してください。"
        )
    if not hints:
        hints.append("最初の `error:` が出ている行周辺で、型・構文・ヘッダ定義を確認してください。")

    if stderr.strip():
        lines.append("--- コンパイラ出力 ---")
        lines.append(stderr.strip())
    lines.append("--- 原因のヒント ---")
    lines.extend(hints)
    return lines


def explain_runtime_error(returncode: int, stderr: str, timed_out: bool) -> tuple[str, list[str]]:
    if timed_out:
        return "TLE", [
            "制限時間内に処理が終わりませんでした。無限ループや計算量過多を確認してください。",
        ]

    hints: list[str] = []
    if returncode == 139 or any(k in stderr for k in ("Segmentation fault", "SEGV", "heap-buffer-overflow", "stack-buffer-overflow")):
        hints.append(
            "メモリ違反 / 範囲外アクセス（RE）です。配列・`vector` のサイズ不足や `0-indexed` / `1-indexed` のズレを確認してください。"
        )
    elif returncode == 136 or any(k in stderr for k in ("Floating point exception", "FPE", "division by zero")):
        hints.append(
            "ゼロ除算（`/` や `%` の右辺が `0`）などの算術例外（RE）です。除数が `0` になり得る条件を確認してください。"
        )
    elif "std::bad_alloc" in stderr:
        hints.append(
            "メモリ確保失敗（`std::bad_alloc`）です。異常に大きい配列サイズや負のサイズ指定を確認してください。"
        )
    elif "std::out_of_range" in stderr:
        hints.append(
            "`.at()` による範囲外参照（`std::out_of_range`）です。インデックス範囲を確認してください。"
        )
    else:
        hints.append(
            f"実行時エラー（終了コード: {returncode}）です。配列範囲・入力終端・未初期化変数を確認してください。"
        )

    if stderr.strip():
        hints.append(f"エラー詳細: {stderr.strip()}")

    return "RE", hints