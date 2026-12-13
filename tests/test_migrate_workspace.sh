#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

TOOL="$TMP/tools/cp-sample-runner"
SOURCE="$TMP/legacy"
mkdir -p "$TOOL/scripts" "$SOURCE/sr" "$SOURCE/my_library/dp" "$SOURCE/settings/manual_samples"

cp "$ROOT/scripts/migrate_workspace.sh" "$TOOL/scripts/"
printf '#include <bits/stdc++.h>\n' > "$SOURCE/sr/pr.cpp"
printf 'template<class T> struct Fenwick {};\n' > "$SOURCE/my_library/dp/fenwick.hpp"
printf '1 2\n' > "$SOURCE/settings/manual_samples/case.in"
printf '3\n' > "$SOURCE/settings/manual_samples/case.out"

bash "$TOOL/scripts/migrate_workspace.sh" "$SOURCE" "$SOURCE"

DEST="$TMP/tools/atcoder"
test -f "$DEST/practice.cpp"
test -f "$TMP/tools/my_library/dp/fenwick.hpp"
test -f "$DEST/testcase/manual/case.in"
test -f "$DEST/testcase/manual/case.out"
grep -q 'problem_url.txt' "$DEST/.gitignore"

printf 'keep me\n' > "$DEST/practice.cpp"
bash "$TOOL/scripts/migrate_workspace.sh" "$SOURCE" "$SOURCE" >/dev/null
grep -q 'keep me' "$DEST/practice.cpp"

echo "[OK] workspace migration test passed"
