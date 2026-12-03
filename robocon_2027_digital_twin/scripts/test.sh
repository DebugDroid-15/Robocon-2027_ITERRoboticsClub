#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WS_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
FAILED=0

if [ -f /opt/ros/jazzy/setup.bash ]; then
  set +u
  # shellcheck disable=SC1091
  source /opt/ros/jazzy/setup.bash
  set -u
fi

echo "=== 1. Source Integrity Verification ==="
if ! python3 "$SCRIPT_DIR/verify_sources.py"; then
  FAILED=1
fi

echo "=== 2. JSON Schema Validation ==="
if ! python3 "$SCRIPT_DIR/validate_schemas.py"; then
  FAILED=1
fi

echo "=== 3. Python Unit Tests (pytest) ==="
PYTHONPATH="$WS_ROOT/src/mustika_engineering:${PYTHONPATH:-}" pytest "$WS_ROOT/src/mustika_engineering/test" "$WS_ROOT/src/mustika_physics/tests" "$WS_ROOT/src/mustika_control/test" "$WS_ROOT/src/mustika_sensors/tests" "$WS_ROOT/src/mustika_autonomy/test" "$WS_ROOT/src/mustika_referee/test" "$WS_ROOT/src/mustika_training/test" "$WS_ROOT/tests/unit" -v || FAILED=1

echo "=== 4. ROS Package Tests (colcon test) ==="
if command -v colcon >/dev/null 2>&1 && [ -d "$WS_ROOT/build" ]; then
  set +u
  # shellcheck disable=SC1091
  source /opt/ros/jazzy/setup.bash
  set -u
  cd "$WS_ROOT"
  colcon test --event-handlers console_direct+ || FAILED=1
  colcon test-result --verbose || FAILED=1
else
  echo "[BLOCKED] colcon test skipped: colcon or build/ not available."
fi

exit "$FAILED"
