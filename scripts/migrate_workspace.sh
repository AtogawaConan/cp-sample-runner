#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 2 || $# -gt 3 ]]; then
  echo "使い方: bash scripts/migrate_workspace.sh SOURCE_ROOT DEST_ROOT [CODE_ROOT]" >&2
  echo "SOURCE_ROOT: my_library/ と settings/manual_samples/ がある旧フォルダー" >&2
  echo "DEST_ROOT: atcoder/ と my_library/ を作成する親フォルダー" >&2
  echo "CODE_ROOT: sr/pr.cpp があるフォルダー（省略時は SOURCE_ROOT）" >&2
  exit 2
fi

SOURCE_LIBRARY_ROOT="$(cd "$1" && pwd)"
DEST_ROOT="$2"
SOURCE_CODE_ROOT="${3:-$SOURCE_LIBRARY_ROOT}"
SOURCE_CODE_ROOT="$(cd "$SOURCE_CODE_ROOT" && pwd)"

mkdir -p "$DEST_ROOT/atcoder/testcase/manual" "$DEST_ROOT/my_library"

if [[ -d "$SOURCE_LIBRARY_ROOT/my_library" ]]; then
  cp -a --update=none "$SOURCE_LIBRARY_ROOT/my_library/." "$DEST_ROOT/my_library/"
  echo "[OK] my_library をコピーしました（既存ファイルは上書きしていません）。"
else
  echo "[INFO] コピー元に my_library はありません: $SOURCE_LIBRARY_ROOT"
fi

if [[ -f "$SOURCE_CODE_ROOT/sr/pr.cpp" ]]; then
  if [[ -e "$DEST_ROOT/atcoder/practice.cpp" ]]; then
    echo "[SKIP] atcoder/practice.cpp が既にあるため上書きしません。"
  else
    cp "$SOURCE_CODE_ROOT/sr/pr.cpp" "$DEST_ROOT/atcoder/practice.cpp"
    echo "[OK] sr/pr.cpp を atcoder/practice.cpp にコピーしました。"
  fi
else
  echo "[INFO] コピー元に sr/pr.cpp はありません: $SOURCE_CODE_ROOT"
fi

if [[ -d "$SOURCE_LIBRARY_ROOT/settings/manual_samples" ]]; then
  cp -a --update=none "$SOURCE_LIBRARY_ROOT/settings/manual_samples/." "$DEST_ROOT/atcoder/testcase/manual/"
  echo "[OK] 手動テストケースをコピーしました。"
fi

GITIGNORE="$DEST_ROOT/atcoder/.gitignore"
touch "$GITIGNORE"

# Ensure appended patterns start on a new line.
if [[ -s "$GITIGNORE" && -n "$(tail -c 1 "$GITIGNORE")" ]]; then
  printf '\n' >> "$GITIGNORE"
fi

for pattern in problem_url.txt testcase/samples/; do
  grep -Fxq "$pattern" "$GITIGNORE" || printf '%s\n' "$pattern" >> "$GITIGNORE"
done

echo
echo "[完了] 移行先: $DEST_ROOT/atcoder"
echo "コピー元のフォルダーは削除していません。動作確認後に整理してください。"
