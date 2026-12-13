#!/usr/bin/env bash
set -Eeuo pipefail

cd "$(dirname "$0")/.."

echo "===== Bash構文チェック ====="
bash -n install.sh uninstall.sh scripts/* tests/*.sh
echo "[OK] Bash構文"

echo
echo "===== Python構文チェック ====="
python3 -m compileall -q settings/runner
echo "[OK] Python構文"

echo
echo "===== インストーラー専用テスト ====="
bash tests/test_install.sh

echo
echo "===== アンインストーラーテスト ====="
bash tests/test_uninstall.sh

echo
echo "===== ワークスペース移行テスト ====="
bash tests/test_migrate_workspace.sh

echo
echo "===== Python自動テスト ====="
PYTHONPATH=settings/runner python3 -m pytest -q

echo
echo "[OK] すべてのテストが成功しました。"
