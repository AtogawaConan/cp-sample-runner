#!/usr/bin/env bash
set -euo pipefail

TOOL_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DEST_ROOT="$(cd "$TOOL_ROOT/.." && pwd)"
SOURCE_LIBRARY_ROOT="\${1:-$TOOL_ROOT}"
SOURCE_CODE_ROOT="\${2:-$SOURCE_LIBRARY_ROOT}"

mkdir -p "$DEST_ROOT/atcoder/testcase/manual" "$DEST_ROOT/my_library"

if [[ -d "$SOURCE_LIBRARY_ROOT/my_library" ]]; then
  cp -an "$SOURCE_LIBRARY_ROOT/my_library/." "$DEST_ROOT/my_library/"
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
  cp -an "$SOURCE_LIBRARY_ROOT/settings/manual_samples/." "$DEST_ROOT/atcoder/testcase/manual/"
  echo "[OK] 手動テストケースをコピーしました。"
fi

if [[ -f "$SOURCE_LIBRARY_ROOT/settings/problem_url.txt" && ! -e "$DEST_ROOT/atcoder/problem_url.txt" ]]; then
  cp "$SOURCE_LIBRARY_ROOT/settings/problem_url.txt" "$DEST_ROOT/atcoder/problem_url.txt"
  echo "[OK] 登録済み問題 URL をコピーしました。"
fi

cat > "$DEST_ROOT/atcoder/.gitignore" <<'EOF'
problem_url.txt
testcase/samples/
EOF

echo
echo "[完了] 移行先: $DEST_ROOT"
echo "次は cd \"$DEST_ROOT/atcoder\" して run を試してください。"
echo "コピー元のフォルダーは削除していません。動作確認後に整理してください。"
