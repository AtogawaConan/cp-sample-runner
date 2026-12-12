#!/usr/bin/env bash
set -euo pipefail

BIN="$HOME/.local/bin"

# Remove only CP Sample Runner launchers.
# The marker identifies current launchers. The second check supports the
# known legacy launcher path used by older releases.
for cmd in cp-runner prob run runm runf; do
  target="$BIN/$cmd"
  [[ -f "$target" ]] || continue

  if grep -q 'CP_SAMPLE_RUNNER_LAUNCHER' "$target"; then
    rm -f "$target"
    echo "[OK] $target を削除しました。"
  elif grep -qE 'exec python3 .*competitiveprograming/CPSampleRunner/cli\.py' "$target"; then
    rm -f "$target"
    echo "[OK] 旧 CP Sample Runner ランチャー $target を削除しました。"
  else
    echo "[KEEP] $target は別のコマンドの可能性があるため残しました。"
  fi
done

# Remove only explicitly managed blocks. Support both the current marker and
# the older marker used by previous installations.
for rc in "$HOME/.bashrc" "$HOME/.zshrc"; do
  [[ -f "$rc" ]] || continue
  python3 - "$rc" <<'PY'
from pathlib import Path
import sys

path = Path(sys.argv[1])
content = path.read_text(encoding="utf-8")
marker_pairs = (
    ("# >>> CP Sample Runner commands >>>", "# <<< CP Sample Runner commands <<<"),
    ("# >>> CP Sample Runner >>>", "# <<< CP Sample Runner <<<"),
)

changed = False
for begin, end in marker_pairs:
    while begin in content:
        before, rest = content.split(begin, 1)
        if end not in rest:
            print(f"[WARN] {path}: 管理ブロックの終了マーカーがないため、残しました。")
            break
        _, after = rest.split(end, 1)
        content = before.rstrip() + "\n" + after.lstrip("\n")
        changed = True

if changed:
    path.write_text(content, encoding="utf-8")
    print(f"[OK] {path} の CP Sample Runner 管理ブロックを削除しました。")
PY
done

APP_DIR="$HOME/.local/share/cp-sample-runner"
if [[ -d "$APP_DIR" ]]; then
  rm -rf -- "$APP_DIR"
  echo "[OK] インストール済みツール本体を削除しました。"
fi

echo "[OK] CP Sample Runner のアンインストールが完了しました。"
echo "作業フォルダー（ソースコード・設定・テストケース・ライブラリ）は削除していません。"
echo "GitHub から取得した更新用フォルダーは必要に応じて別途削除してください。"
