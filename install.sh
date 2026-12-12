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
cat > "$BIN_DIR/cp-runner" <<LAUNCHER
#!/usr/bin/env bash
set -euo pipefail
exec python3 "$APP_DIR/cli.py" "\$@"
LAUNCHER
chmod +x "$BIN_DIR/cp-runner"
case ":$PATH:" in
  *":$BIN_DIR:"*) ;;
  *) echo "PATHに $BIN_DIR を追加してください: export PATH=\"\$HOME/.local/bin:\$PATH\"" ;;
esac
echo "[OK] CP Sample Runner をインストールしました。"
echo "次は任意の作業フォルダーで cp-runner init を実行してください。"
