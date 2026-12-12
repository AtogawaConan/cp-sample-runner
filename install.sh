#!/usr/bin/env bash
set -euo pipefail

SOURCE_DIR="$(cd "$(dirname "$0")" && pwd)"
APP_DIR="$HOME/.local/share/cp-sample-runner"
BIN_DIR="$HOME/.local/bin"

mkdir -p "$BIN_DIR" "$(dirname "$APP_DIR")"
if [ "$SOURCE_DIR" != "$APP_DIR" ]; then
  mkdir -p "$APP_DIR"
  cp -a "$SOURCE_DIR/." "$APP_DIR/"
fi

write_launcher() {
  local name="$1"
  local command="$2"
  local target="$BIN_DIR/$name"

  # Never silently replace an unrelated program in ~/.local/bin.
  if [ -e "$target" ] && ! grep -qE 'CP_SAMPLE_RUNNER_LAUNCHER|cli\.py' "$target"; then
    echo "[ERROR] $target は既に存在し、CP Sample Runner のコマンドと確認できません。"
    echo "内容を確認し、不要な旧コマンドなら手動で削除してから再実行してください。"
    return 1
  fi

  cat > "$target" <<LAUNCHER
#!/usr/bin/env bash
# CP_SAMPLE_RUNNER_LAUNCHER
set -euo pipefail
if [ -n "$command" ]; then
  exec python3 "$APP_DIR/cli.py" "$command" "\$@"
else
  exec python3 "$APP_DIR/cli.py" "\$@"
fi
LAUNCHER
  chmod +x "$target"
}

write_launcher "cp-runner" ""
write_launcher "prob" "prob"
write_launcher "run" "run"
write_launcher "runm" "runm"
write_launcher "runf" "runf"

# Remove older shell aliases/functions that would shadow the new commands.
RC_FILE=""
case "$(basename "\${SHELL:-bash}")" in
  zsh) RC_FILE="$HOME/.zshrc" ;;
  *)   RC_FILE="$HOME/.bashrc" ;;
esac

if [ -n "$RC_FILE" ]; then
  touch "$RC_FILE"
  if ! grep -q "# >>> CP Sample Runner commands >>>" "$RC_FILE"; then
    cat >> "$RC_FILE" <<'RC'

# >>> CP Sample Runner commands >>>
for _cp_cmd in prob run runm runf showcache listcache deletecache; do
  unalias "$_cp_cmd" 2>/dev/null || true
  unset -f "$_cp_cmd" 2>/dev/null || true
done
unset _cp_cmd
export PATH="$HOME/.local/bin:$PATH"
# <<< CP Sample Runner commands <<<
RC
  fi
fi

case ":$PATH:" in
  *":$BIN_DIR:"*) ;;
  *) echo "現在のターミナルにも PATH を反映するには: export PATH=\"$BIN_DIR:\$PATH\"" ;;
esac

echo "[OK] CP Sample Runner をインストールしました。"
echo "[OK] cp-runner / prob / run / runm / runf を利用できます。"
echo "設定を反映するにはターミナルを開き直すか、source ~/.bashrc（Zsh は source ~/.zshrc）を実行してください。"
