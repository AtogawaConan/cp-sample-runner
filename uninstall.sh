#!/usr/bin/env bash
set -euo pipefail

BIN="$HOME/.local/bin"
for cmd in cp-runner prob run runm runf; do
  target="$BIN/$cmd"
  if [[ -f "$target" ]] && grep -q 'CP_SAMPLE_RUNNER_LAUNCHER' "$target"; then
    rm -f "$target"
  fi
done

for rc in "$HOME/.bashrc" "$HOME/.zshrc"; do
  if [[ -f "$rc" ]]; then
    python3 - "$rc" <<'PY'
from pathlib import Path
import sys

path = Path(sys.argv[1])
content = path.read_text(encoding="utf-8")
begin = "# >>> CP Sample Runner commands >>>"
end = "# <<< CP Sample Runner commands <<<"
if begin in content and end in content:
    before, rest = content.split(begin, 1)
    _, after = rest.split(end, 1)
    path.write_text(before.rstrip() + "\n" + after.lstrip("\n"), encoding="utf-8")
PY
  fi
done

rm -rf "$HOME/.local/share/cp-sample-runner"
echo "[OK] CP Sample Runner のコマンドとインストール済み本体を削除しました。"
echo "作業フォルダー内のソースコード・設定・テストケースは削除していません。"
