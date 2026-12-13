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
printf '#include <bits/stdc++.h>\\n' > "$SOURCE/sr/pr.cpp"
printf 'template<class T> struct Fenwick {};\\n' > "$SOURCE/my_library/dp/fenwick.hpp"
printf '1 2\\n' > "$SOURCE/settings/manual_samples/case.in"
printf '3\\n' > "$SOURCE/settings/manual_samples/case.out"
printf 'my-custom-setting\\n' > "$DEST/atcoder/.gitignore"

bash "$TOOL/scripts/migrate_workspace.sh" "$SOURCE" "$DEST" "$SOURCE"

test -f "$DEST/atcoder/practice.cpp"
test -f "$DEST/my_library/dp/fenwick.hpp"
test -f "$DEST/atcoder/testcase/manual/case.in"
test -f "$DEST/atcoder/testcase/manual/case.out"
grep -Fxq 'my-custom-setting' "$DEST/atcoder/.gitignore"
grep -Fxq 'problem_url.txt' "$DEST/atcoder/.gitignore"

printf 'keep me\\n' > "$DEST/atcoder/practice.cpp"
bash "$TOOL/scripts/migrate_workspace.sh" "$SOURCE" "$DEST" "$SOURCE" >/dev/null
grep -q 'keep me' "$DEST/atcoder/practice.cpp"

if bash "$TOOL/scripts/migrate_workspace.sh" >/dev/null 2>&1; then
  echo "[FAIL] missing arguments should be rejected" >&2
  exit 1
fi

echo "[OK] workspace migration test passed"
