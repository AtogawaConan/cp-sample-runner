#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BIN="$HOME/.local/bin"
BASHRC="$HOME/.bashrc"
mkdir -p "$BIN"
for cmd in prob run runm runf showcache listcache deletecache; do
  cat > "$BIN/$cmd" <<LAUNCHER
#!/usr/bin/env bash
set -euo pipefail
export ATCODER_PROJECT_ROOT="$ROOT"
exec python3 "\$ATCODER_PROJECT_ROOT/cli.py" "$cmd" "\$@"
LAUNCHER
  chmod +x "$BIN/$cmd"
done

# 既存の同名Bash関数・aliasが新しいコマンドを上書きしないようにする。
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
echo "[OK] ~/.bashrc にコマンド設定を追加しました。"
echo "次のコマンドを実行して設定を反映してください:"
echo "source ~/.bashrc"
echo "その後、prob URL / run が使えます。"
echo "依存: Python 3.10+、g++、online-judge-tools (oj)"
