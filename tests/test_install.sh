#!/usr/bin/env bash
set -Eeuo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TEST_BASE="$(mktemp -d)"
trap 'rm -rf "$TEST_BASE"' EXIT

export PATH
ORIGINAL_PATH="$PATH"

run_install() {
  local home="$1"
  HOME="$home" SHELL=/bin/bash PATH="$ORIGINAL_PATH" \
    bash "$ROOT/install.sh"
}

echo "===== 1. 初回インストール ====="
HOME1="$TEST_BASE/home1"
mkdir -p "$HOME1"

run_install "$HOME1"

APP="$HOME1/.local/share/cp-sample-runner"
BIN="$HOME1/.local/bin"

test -f "$APP/cli.py"
for name in cp-runner prob run runm runf; do
  test -x "$BIN/$name"
  grep -Fq 'CP_SAMPLE_RUNNER_LAUNCHER' "$BIN/$name"
done
echo "[OK] 初回インストール"

echo
echo "===== 1.5 ランチャー更新内容の検証 ====="
EXPECTED="$TEST_BASE/expected-launchers"
mkdir -p "$EXPECTED"

for name in cp-runner prob run runm runf; do
  cp "$BIN/$name" "$EXPECTED/$name"
done

printf '%s\n' '# TAMPERED' >> "$BIN/run"
run_install "$HOME1"

for name in cp-runner prob run runm runf; do
  cmp "$EXPECTED/$name" "$BIN/$name"
done

echo "[OK] 5個すべてのランチャーが正しい内容に更新されました"

echo
echo "===== 2. 古いファイルの除去と再更新 ====="
mkdir -p "$APP/obsolete-test"
echo old > "$APP/obsolete-test/old.txt"

run_install "$HOME1"

test ! -e "$APP/obsolete-test"
test -f "$APP/cli.py"
echo "[OK] 再更新で古いファイルを除去"

echo
echo "===== 3. 連続更新の重複確認 ====="
run_install "$HOME1"
run_install "$HOME1"

count="$(grep -c '^# >>> CP Sample Runner commands >>>$' "$HOME1/.bashrc")"
test "$count" -eq 1
echo "[OK] 管理ブロックは1個だけ"

echo
echo "===== 4. PATH正規化確認 ====="
TEST_PATH="$HOME1/atcoder/AtCoder/settings:/usr/bin:/usr/bin:/bin"

HOME="$HOME1" PATH="$TEST_PATH" bash --noprofile --norc -c '
  source "$HOME/.bashrc"
  [[ ":$PATH:" == *":$HOME/.local/bin:"* ]]
  [[ ":$PATH:" != *":$HOME/atcoder/AtCoder/settings:"* ]]
  [[ "$(printf "%s" "$PATH" | tr ":" "\n" | sort | uniq -d | wc -l)" -eq 0 ]]
'
echo "[OK] 古いPATH除去・重複排除・local/bin追加"

echo
echo "===== 5. 無関係なコマンドの保護 ====="
HOME2="$TEST_BASE/home2"
mkdir -p "$HOME2/.local/bin"
printf '#!/bin/sh\necho user command\n' > "$HOME2/.local/bin/runf"
cp "$HOME2/.local/bin/runf" "$TEST_BASE/runf.original"

if run_install "$HOME2" >"$TEST_BASE/conflict.log" 2>&1; then
  echo "[FAIL] 競合するコマンドがあるのにインストールできました。" >&2
  exit 1
fi

cmp "$HOME2/.local/bin/runf" "$TEST_BASE/runf.original"
test ! -e "$HOME2/.local/share/cp-sample-runner"
test ! -e "$HOME2/.local/bin/cp-runner"
echo "[OK] 競合時に既存コマンドとアプリを保護"

echo
echo "===== 6. シンボリックリンクの保護 ====="
HOME3="$TEST_BASE/home3"
mkdir -p "$HOME3/.local/bin"
ln -s "$TEST_BASE/nonexistent" "$HOME3/.local/bin/run"

if run_install "$HOME3" >"$TEST_BASE/symlink.log" 2>&1; then
  echo "[FAIL] シンボリックリンクを検出できませんでした。" >&2
  exit 1
fi

test -L "$HOME3/.local/bin/run"
test ! -e "$HOME3/.local/share/cp-sample-runner"
echo "[OK] 壊れたシンボリックリンクを保護"


echo
echo "===== 7. 更新失敗時のロールバック検証 ====="

HOME4="$TEST_BASE/home4"
mkdir -p "$HOME4"

run_install "$HOME4"

APP4="$HOME4/.local/share/cp-sample-runner"
BIN4="$HOME4/.local/bin"
RC4="$HOME4/.bashrc"
BACKUP4="$TEST_BASE/rollback-launchers"
mkdir -p "$BACKUP4"

# 旧アプリだけに存在するファイルを作る。
echo "old application marker" > "$APP4/rollback-marker.txt"

# 旧ランチャーの内容を保存し、復元を検証できるようにする。
for name in cp-runner prob run runm runf; do
  printf '# rollback-test-marker\n' >> "$BIN4/$name"
  cp "$BIN4/$name" "$BACKUP4/$name"
done

# ユーザー独自のシェル設定を追加する。
printf '\nexport ROLLBACK_TEST_SETTING=preserve\n' >> "$RC4"
cp "$RC4" "$TEST_BASE/rollback-bashrc.original"

# 5個目のランチャー配置直前に意図的に終了させる。
export CP_RUNNER_TEST_FAIL_BEFORE_COMMAND=runf

if run_install "$HOME4" >"$TEST_BASE/rollback.log" 2>&1; then
  echo "[FAIL] 意図的な失敗が発生しませんでした。" >&2
  cat "$TEST_BASE/rollback.log"
  exit 1
fi

unset CP_RUNNER_TEST_FAIL_BEFORE_COMMAND

grep -Fq '[TEST] 意図的な失敗: runf の配置直前' "$TEST_BASE/rollback.log"

# 旧アプリ本体が復元されたことを確認する。
test -f "$APP4/rollback-marker.txt"
grep -Fxq 'old application marker' "$APP4/rollback-marker.txt"

# 5個すべてのランチャーが復元されたことを確認する。
for name in cp-runner prob run runm runf; do
  cmp "$BACKUP4/$name" "$BIN4/$name"
done

# シェル設定が変更されていないことを確認する。
cmp "$TEST_BASE/rollback-bashrc.original" "$RC4"

# トランザクション一時フォルダーが残っていないことを確認する。
if find "$HOME4/.local/share" -maxdepth 1 \
  -name '.cp-sample-runner-tx.*' -print -quit | grep -q .; then
  echo "[FAIL] 一時トランザクションフォルダーが残っています。" >&2
  exit 1
fi

echo "[OK] 旧アプリ本体を復元"
echo "[OK] 5個のランチャーをすべて復元"
echo "[OK] .bashrc を元の状態に維持"
echo "[OK] 一時トランザクションフォルダーを清掃"
echo "[OK] ロールバック検証成功"

echo
echo
echo "===== 8. .bashrc 置換後のロールバック検証 ====="

HOME5="$TEST_BASE/home5"
mkdir -p "$HOME5"
run_install "$HOME5"

APP5="$HOME5/.local/share/cp-sample-runner"
BIN5="$HOME5/.local/bin"
RC5="$HOME5/.bashrc"
BACKUP5="$TEST_BASE/rollback-after-rc"
mkdir -p "$BACKUP5"

echo "old application marker" > "$APP5/rollback-marker.txt"

for name in cp-runner prob run runm runf; do
  printf '# rollback-after-rc-marker\n' >> "$BIN5/$name"
  cp "$BIN5/$name" "$BACKUP5/$name"
done

printf '\nexport ROLLBACK_AFTER_RC_SETTING=preserve\n' >> "$RC5"
cp "$RC5" "$BACKUP5/bashrc"

export CP_RUNNER_TEST_FAIL_AFTER_RC=1

if run_install "$HOME5" >"$TEST_BASE/rollback-after-rc.log" 2>&1; then
  echo "[FAIL] 意図的な失敗が発生しませんでした。" >&2
  cat "$TEST_BASE/rollback-after-rc.log"
  exit 1
fi

unset CP_RUNNER_TEST_FAIL_AFTER_RC

grep -Fq '[TEST] 意図的な失敗: シェル設定置換後' \
  "$TEST_BASE/rollback-after-rc.log"

test -f "$APP5/rollback-marker.txt"
grep -Fxq 'old application marker' "$APP5/rollback-marker.txt"

for name in cp-runner prob run runm runf; do
  cmp "$BACKUP5/$name" "$BIN5/$name"
done

cmp "$BACKUP5/bashrc" "$RC5"

if find "$HOME5/.local/share" -maxdepth 1 \
  -name '.cp-sample-runner-tx.*' -print -quit | grep -q .; then
  echo "[FAIL] 一時フォルダーが残っています。" >&2
  exit 1
fi

echo "[OK] 旧アプリ本体を復元"
echo "[OK] 5個のランチャーをすべて復元"
echo "[OK] 更新前の .bashrc を完全復元"
echo "[OK] 一時フォルダーを清掃"
echo "[OK] .bashrc 置換後のロールバック検証成功"

echo
echo "===== 9. 無関係な既存アプリの保護 ====="
HOME6="$TEST_BASE/home6"
APP6="$HOME6/.local/share/cp-sample-runner"
mkdir -p "$APP6"
printf 'user data must survive\\n' > "$APP6/important.txt"
cp "$APP6/important.txt" "$TEST_BASE/important.original"

if run_install "$HOME6" >"$TEST_BASE/unknown-app.log" 2>&1; then
  echo "[FAIL] 無関係なアプリを置き換えてしまいました。" >&2
  exit 1
fi

cmp "$APP6/important.txt" "$TEST_BASE/important.original"
test ! -e "$HOME6/.local/bin/cp-runner"
echo "[OK] 無関係な既存アプリを保護"

echo
echo "===== 10. 初期検証失敗時の一時ファイル清掃 ====="
HOME7="$TEST_BASE/home7"
mkdir -p "$HOME7"
  printf '%s\n' '# >>> CP Sample Runner commands >>>' > "$HOME7/.bashrc"
cp "$HOME7/.bashrc" "$TEST_BASE/malformed-bashrc.original"

if run_install "$HOME7" >"$TEST_BASE/malformed-rc.log" 2>&1; then
  echo "[FAIL] 不正な管理ブロックを検出できませんでした。" >&2
  exit 1
fi

cmp "$HOME7/.bashrc" "$TEST_BASE/malformed-bashrc.original"
if find "$HOME7" -maxdepth 1 -name '.cp-sample-runner-rc.*' -print -quit | grep -q .; then
  echo "[FAIL] RC一時ファイルが残っています。" >&2
  exit 1
fi
test ! -e "$HOME7/.local/share/cp-sample-runner"
echo "[OK] 初期検証失敗時も設定と一時ファイルを保護"

echo "[OK] インストーラー専用テストがすべて成功しました。"
