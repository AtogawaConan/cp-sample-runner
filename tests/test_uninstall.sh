#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TEST_HOME="$(mktemp -d)"
trap 'rm -rf "$TEST_HOME"' EXIT

mkdir -p "$TEST_HOME/.local/bin" "$TEST_HOME/.local/share/cp-sample-runner"
cat > "$TEST_HOME/.bashrc" <<'RC'
export USER_SETTING=keep
# >>> CP Sample Runner >>>
unset -f run 2>/dev/null || true
# <<< CP Sample Runner <<<
# >>> CP Sample Runner commands >>>
export PATH="$HOME/.local/bin:$PATH"
# <<< CP Sample Runner commands <<<
RC

cat > "$TEST_HOME/.local/bin/cp-runner" <<'SH'
#!/usr/bin/env bash
# CP_SAMPLE_RUNNER_LAUNCHER
SH
cat > "$TEST_HOME/.local/bin/prob" <<'SH'
#!/usr/bin/env bash
exec python3 "/home/example/competitiveprograming/CPSampleRunner/cli.py" "prob" "$@"
SH
cat > "$TEST_HOME/.local/bin/run" <<'SH'
#!/usr/bin/env bash
echo "unrelated user command"
SH
cat > "$TEST_HOME/.local/bin/runm" <<'SH'
#!/usr/bin/env bash
# CP_SAMPLE_RUNNER_LAUNCHER
SH
cat > "$TEST_HOME/.local/bin/deletecache" <<'SH'
#!/usr/bin/env bash
echo "unrelated helper"
SH
touch "$TEST_HOME/.local/share/cp-sample-runner/cli.py"

HOME="$TEST_HOME" bash "$ROOT/uninstall.sh"

test ! -e "$TEST_HOME/.local/bin/cp-runner"
test ! -e "$TEST_HOME/.local/bin/prob"
test ! -e "$TEST_HOME/.local/bin/runm"
test -e "$TEST_HOME/.local/bin/run"
test -e "$TEST_HOME/.local/bin/deletecache"
test ! -d "$TEST_HOME/.local/share/cp-sample-runner"
grep -Fx 'export USER_SETTING=keep' "$TEST_HOME/.bashrc"
if grep -q 'CP Sample Runner' "$TEST_HOME/.bashrc"; then
  echo "[FAIL] CP Sample Runner の管理ブロックが残っています。" >&2
  exit 1
fi

echo "[OK] アンインストールの安全性テストに成功しました。"
