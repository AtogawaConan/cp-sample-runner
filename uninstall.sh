#!/usr/bin/env bash
set -euo pipefail
BIN="$HOME/.local/bin"
for cmd in prob run runm runf showcache listcache deletecache; do
  if [[ -f "$BIN/$cmd" ]] && grep -q 'cli.py' "$BIN/$cmd"; then
    rm -f "$BIN/$cmd"
  fi
done
if [[ -f "$HOME/.bashrc" ]]; then
  python3 - "$HOME/.bashrc" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
s = p.read_text(encoding="utf-8")
begin, end = "# >>> CP Sample Runner >>>", "# <<< CP Sample Runner <<<"
if begin in s and end in s:
    before, rest = s.split(begin, 1)
    _, after = rest.split(end, 1)
    p.write_text(before.rstrip() + "\n" + after.lstrip("\n"), encoding="utf-8")
PY
fi
echo "[OK] Sample Runner のコマンドとシェル設定を削除しました。"
