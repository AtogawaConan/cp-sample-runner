#!/usr/bin/env bash

set -e

cd "$(dirname "$0")/.."

echo "===== Python構文チェック ====="
python3 -m compileall -q settings/runner

echo
echo "===== 自動テスト ====="
PYTHONPATH=settings/runner python3 -m pytest -v

echo
echo "===== すべてのテストが成功しました ====="
