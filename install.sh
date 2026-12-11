#!/usr/bin/env bash
set -euo pipefail
TOOL_ROOT="$(cd "$(dirname "$0")" && pwd)"
BIN="$HOME/.local/bin"
BASHRC="$HOME/.bashrc"
mkdir -p "$BIN"
for cmd in prob run runm runf showcache listcache deletecache; do
  cat > "$BIN/$cmd" <<LAUNCHER
#!/usr/bin/env bash
set -euo pipefail
exec python3 "$TOOL_ROOT/cli.py" "$cmd" "\$@"
LAUNCHER
  chmod +x "$BIN/$cmd"
done
MARKER_BEGIN="# >>> CP Sample Runner >>>"
MARKER_END="# <<< CP Sample Runner <<<"
if ! grep -Fq "$MARKER_BEGIN" "$BASHRC" 2>/dev/null; then
  {
    echo
    echo "$MARKER_BEGIN"
    echo 'export PATH="$HOME/.local/bin:$PATH"'
    echo 'for _cp_cmd in prob run runm runf showcache listcache deletecache; do'
    echo '  unset -f "$_cp_cmd" 2>/dev/null || true'
    echo '  unalias "$_cp_cmd" 2>/dev/null || true'
    echo 'done'
    echo 'unset _cp_cmd'
    echo "$MARKER_END"
  } >> "$BASHRC"
fi
echo "[OK] コマンドを $BIN にインストールしました。"
echo "source ~/.bashrc を実行してください。"
echo "各コマンドは実行したフォルダーを作業場所として扱います。"
