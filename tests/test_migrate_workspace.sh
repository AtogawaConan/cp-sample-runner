#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

TOOL="$TMP/tools/cp-sample-runner"
SOURCE="$TMP/legacy"
DEST="$TMP/competitiveprograming"
mkdir -p "$TOOL/scripts" "$SOURCE/sr" "$SOURCE/my_library/dp" "$SOURCE/settings/manual_samples" "$DEST/atcoder"

cp "$ROOT/scripts/migrate_workspace.sh" "$TOOL/scripts/"
printf '#include <bits/stdc++.h>\n' > "$SOURCE/sr/pr.cpp"
printf 'template<class T> struct Fenwick {};\n' > "$SOURCE/my_library/dp/fenwick.hpp"
printf '1 2\n' > "$SOURCE/settings/manual_samples/case.in"
printf '3\n' > "$SOURCE/settings/manual_samples/case.out"
printf 'my-custom-setting' > "$DEST/atcoder/.gitignore"

bash "$TOOL/scripts/migrate_workspace.sh" "$SOURCE" "$DEST" "$SOURCE"

test -f "$DEST/atcoder/practice.cpp"
test -f "$DEST/my_library/dp/fenwick.hpp"
test -f "$DEST/atcoder/testcase/manual/case.in"
test -f "$DEST/atcoder/testcase/manual/case.out"
grep -Fxq 'my-custom-setting' "$DEST/atcoder/.gitignore"
grep -Fxq 'problem_url.txt' "$DEST/atcoder/.gitignore"

printf 'keep me\n' > "$DEST/atcoder/practice.cpp"
bash "$TOOL/scripts/migrate_workspace.sh" "$SOURCE" "$DEST" "$SOURCE" >/dev/null
grep -q 'keep me' "$DEST/atcoder/practice.cpp"

echo
echo "===== 既存ライブラリ・手動ケースの上書き防止 ====="

# Destination files must survive migration unchanged.
printf 'keep existing library\n' > "$DEST/my_library/dp/fenwick.hpp"
printf 'keep existing manual input\n' > "$DEST/atcoder/testcase/manual/case.in"

# New source files must still be copied.
printf 'new library file\n' > "$SOURCE/my_library/dp/new.hpp"
printf 'new manual input\n' > "$SOURCE/settings/manual_samples/case2.in"
printf 'new manual output\n' > "$SOURCE/settings/manual_samples/case2.out"

bash "$TOOL/scripts/migrate_workspace.sh" "$SOURCE" "$DEST" "$SOURCE" >/dev/null

grep -Fxq 'keep existing library' "$DEST/my_library/dp/fenwick.hpp"
grep -Fxq 'keep existing manual input' "$DEST/atcoder/testcase/manual/case.in"
grep -Fxq 'new library file' "$DEST/my_library/dp/new.hpp"
grep -Fxq 'new manual input' "$DEST/atcoder/testcase/manual/case2.in"
grep -Fxq 'new manual output' "$DEST/atcoder/testcase/manual/case2.out"

echo "[OK] 既存ファイルを保持し、新規ファイルだけ追加"

if bash "$TOOL/scripts/migrate_workspace.sh" >/dev/null 2>&1; then
  echo "[FAIL] missing arguments should be rejected" >&2
  exit 1
fi

echo "[OK] workspace migration test passed"
