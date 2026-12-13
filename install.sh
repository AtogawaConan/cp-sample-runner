#!/usr/bin/env bash
set -Eeuo pipefail

SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP_DIR="$HOME/.local/share/cp-sample-runner"
BIN_DIR="$HOME/.local/bin"
APP_PARENT="$(dirname "$APP_DIR")"

COMMANDS=(cp-runner prob run runm runf)

if [[ "$SOURCE_DIR" == "$APP_DIR" ]]; then
  echo "[ERROR] ソースとインストール先が同じです。更新用フォルダーから実行してください。"
  exit 1
fi

case "$SOURCE_DIR/" in
  "$APP_DIR/"*)
    echo "[ERROR] ソースがインストール先の内部にあります。"
    exit 1
    ;;
esac

case "$APP_DIR/" in
  "$SOURCE_DIR/"*)
    echo "[ERROR] インストール先がソースディレクトリの内部にあります。"
    exit 1
    ;;
esac

# Validate the existing application path.
if [[ -L "$APP_DIR" ]]; then
  echo "[ERROR] インストール先がシンボリックリンクです。変更せず停止します。"
  exit 1
fi

if [[ -e "$APP_DIR" && ! -d "$APP_DIR" ]]; then
  echo "[ERROR] インストール先がディレクトリではありません。"
  exit 1
fi

# Do not replace an unknown directory in the application location.
if [[ -d "$APP_DIR" ]]; then
  if [[ ! -f "$APP_DIR/cli.py" ||
        ! -f "$APP_DIR/settings/settings.json" ||
        ! -f "$APP_DIR/README.md" ]] ||
     ! grep -Fq '# CP Sample Runner' "$APP_DIR/README.md"; then
    echo "[ERROR] インストール先が CP Sample Runner と確認できません。変更せず停止します。"
    exit 1
  fi
fi

# Validate every launcher before changing anything.
for name in "${COMMANDS[@]}"; do
  target="$BIN_DIR/$name"

  if [[ -L "$target" ]]; then
    echo "[ERROR] ランチャーがシンボリックリンクです: $target"
    exit 1
  fi

  if [[ -e "$target" ]]; then
    if [[ ! -f "$target" ]] ||
       { ! grep -Fq 'CP_SAMPLE_RUNNER_LAUNCHER' "$target" &&
         ! grep -Fq 'competitiveprograming/CPSampleRunner/cli.py' "$target"; }; then
      echo "[ERROR] 別のプログラムと判断したため変更しません: $target"
      exit 1
    fi
  fi
done

# Select the active shell configuration.
case "$(basename "${SHELL:-bash}")" in
  zsh) RC_FILE="$HOME/.zshrc" ;;
  *)   RC_FILE="$HOME/.bashrc" ;;
esac

# Register cleanup before creating any temporary files.
RC_TEMP=""
TX_DIR=""
APP_TOUCHED=0
RC_TOUCHED=0
CHANGED_COMMANDS=()
COMMITTED=0

rollback() {
  local status=$?
  trap - EXIT

  if [[ "$status" -ne 0 && "$COMMITTED" -eq 0 ]]; then
    echo "[WARN] 更新に失敗しました。変更を復元します。"

    if [[ "$APP_TOUCHED" -eq 1 && -n "$TX_DIR" ]]; then
      rm -rf -- "$APP_DIR"
      if [[ -d "$TX_DIR/app.old" ]]; then
        mv -- "$TX_DIR/app.old" "$APP_DIR"
        echo "[OK] 旧アプリを復元しました。"
      fi
    fi

    if [[ -n "$TX_DIR" ]]; then
      for name in "${CHANGED_COMMANDS[@]}"; do
        target="$BIN_DIR/$name"
        if [[ -f "$TX_DIR/bin.old/$name" ]]; then
          cp -a "$TX_DIR/bin.old/$name" "$target"
        else
          rm -f -- "$target"
        fi
      done

      if [[ "$RC_TOUCHED" -eq 1 ]]; then
        if [[ -f "$TX_DIR/rc.old" ]]; then
          cp -a "$TX_DIR/rc.old" "$RC_FILE"
        else
          rm -f -- "$RC_FILE"
        fi
      fi
    fi
  fi

  if [[ -n "$RC_TEMP" ]]; then
    rm -f -- "$RC_TEMP"
  fi
  if [[ -n "$TX_DIR" ]]; then
    rm -rf -- "$TX_DIR"
  fi
  exit "$status"
}
trap rollback EXIT

# Create and validate the new shell configuration before installation.
RC_TEMP="$(mktemp "$HOME/.cp-sample-runner-rc.XXXXXX")"
if [[ -f "$RC_FILE" ]]; then
  cp -a "$RC_FILE" "$RC_TEMP"
else
  : > "$RC_TEMP"
fi

python3 - "$RC_TEMP" <<'PY'
from pathlib import Path
import sys

path = Path(sys.argv[1])
content = path.read_text(encoding="utf-8")

pairs = (
    ("# >>> CP Sample Runner commands >>>",
     "# <<< CP Sample Runner commands <<<"),
    ("# >>> CP Sample Runner >>>",
     "# <<< CP Sample Runner <<<"),
)

for begin, end in pairs:
    while begin in content:
        before, rest = content.split(begin, 1)
        if end not in rest:
            raise SystemExit(
                f"[ERROR] 管理ブロックの終了マーカーがありません: {begin}"
            )
        _, after = rest.split(end, 1)
        content = before.rstrip() + "\n" + after.lstrip("\n")

managed = r'''# >>> CP Sample Runner commands >>>
# Normalize inherited PATH and remove the obsolete AtCoder settings path.
_cp_old_path="$HOME/atcoder/AtCoder/settings"
_cp_new_path=""
_cp_seen=":"
IFS=: read -r -a _cp_path_parts <<< "$PATH"

for _cp_path_part in "${_cp_path_parts[@]}"; do
  [[ -n "$_cp_path_part" ]] || continue
  [[ "$_cp_path_part" != "$_cp_old_path" ]] || continue

  case "$_cp_seen" in
    *":$_cp_path_part:"*) ;;
    *)
      _cp_new_path="${_cp_new_path:+$_cp_new_path:}$_cp_path_part"
      _cp_seen="${_cp_seen}${_cp_path_part}:"
      ;;
  esac
done

# Ensure the Runner commands are available.
case "$_cp_seen" in
  *":$HOME/.local/bin:"*) ;;
  *)
    _cp_new_path="$HOME/.local/bin${_cp_new_path:+:$_cp_new_path}"
    ;;
esac

PATH="$_cp_new_path"
export PATH
unset _cp_old_path _cp_new_path _cp_seen _cp_path_parts _cp_path_part

# Prevent aliases/functions from shadowing Runner commands.
for _cp_cmd in prob run runm runf; do
  unalias "$_cp_cmd" 2>/dev/null || true
  unset -f "$_cp_cmd" 2>/dev/null || true
done
unset _cp_cmd
# <<< CP Sample Runner commands <<<'''

path.write_text(content.rstrip() + "\n\n" + managed + "\n", encoding="utf-8")
PY

# Create required parent directories only after path and launcher validation.
mkdir -p "$BIN_DIR" "$APP_PARENT"

# Create a temporary transaction area on the application filesystem.
TX_DIR="$(mktemp -d "$APP_PARENT/.cp-sample-runner-tx.XXXXXX")"
STAGE_DIR="$TX_DIR/app.new"
mkdir -p "$STAGE_DIR"
mkdir -p "$TX_DIR/bin.new" "$TX_DIR/bin.old"

# Build a clean staged copy.
tar \
  --exclude=".git" \
  --exclude="*/.git" \
  --exclude="__pycache__" \
  --exclude="*/__pycache__" \
  --exclude=".pytest_cache" \
  --exclude="*/.pytest_cache" \
  --exclude="*.pyc" \
  -cf - -C "$SOURCE_DIR" . |
  tar -xf - -C "$STAGE_DIR"

test -f "$STAGE_DIR/cli.py"
test -f "$STAGE_DIR/settings/settings.json"

python3 - "$STAGE_DIR" <<'PY'
import ast
from pathlib import Path
import sys

root = Path(sys.argv[1])
files = sorted(root.rglob("*.py"))
if not files:
    raise SystemExit("[ERROR] Pythonファイルがありません。")

for file in files:
    ast.parse(file.read_text(encoding="utf-8"), filename=str(file))

print(f"[OK] Python構文検査: {len(files)} files")
PY

# Prepare all launchers before replacing the installed application.
for name in "${COMMANDS[@]}"; do
  case "$name" in
    cp-runner) command="" ;;
    *) command="$name" ;;
  esac

  cat > "$TX_DIR/bin.new/$name" <<LAUNCHER
#!/usr/bin/env bash
# CP_SAMPLE_RUNNER_LAUNCHER
set -euo pipefail
exec python3 "$APP_DIR/cli.py" ${command:+"$command"} "\$@"
LAUNCHER
  chmod 755 "$TX_DIR/bin.new/$name"
done

# Save the old application and launchers for rollback.
if [[ -d "$APP_DIR" ]]; then
  mv -- "$APP_DIR" "$TX_DIR/app.old"
fi
APP_TOUCHED=1

mv -- "$STAGE_DIR" "$APP_DIR"

for name in "${COMMANDS[@]}"; do
  target="$BIN_DIR/$name"

  if [[ -e "$target" ]]; then
    cp -a "$target" "$TX_DIR/bin.old/$name"
  fi

  CHANGED_COMMANDS+=("$name")

  # Test-only failure injection for rollback verification.
  if [[ "${CP_RUNNER_TEST_FAIL_BEFORE_COMMAND:-}" == "$name" ]]; then
    echo "[TEST] 意図的な失敗: $name の配置直前" >&2
    exit 97
  fi

  mv -f -- "$TX_DIR/bin.new/$name" "$target"
done

# Replace only the managed shell configuration.
if [[ -f "$RC_FILE" ]]; then
  cp -a "$RC_FILE" "$TX_DIR/rc.old"
fi
RC_TOUCHED=1
mv -f -- "$RC_TEMP" "$RC_FILE"

# Test-only failure injection for rollback verification.
if [[ "${CP_RUNNER_TEST_FAIL_AFTER_RC:-}" == "1" ]]; then
  echo "[TEST] 意図的な失敗: シェル設定置換後" >&2
  exit 98
fi

COMMITTED=1

echo "[OK] アプリ本体を更新しました。"
echo "[OK] 5個のランチャーを更新しました。"
echo "[OK] シェル設定を重複なく更新しました。"
echo "[OK] CP Sample Runner のインストールが完了しました。"
echo "新しい設定はターミナルを開き直すか、source $RC_FILE で反映できます。"
