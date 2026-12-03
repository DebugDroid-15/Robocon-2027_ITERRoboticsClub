#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WS_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
LOG_DIR="$WS_ROOT/artifacts/reports"
mkdir -p "$LOG_DIR"

if [ ! -f /opt/ros/jazzy/setup.bash ]; then
  echo "[ERROR] /opt/ros/jazzy/setup.bash not found." >&2
  exit 1
fi
set +u
# shellcheck disable=SC1091
source /opt/ros/jazzy/setup.bash
set -u

if ! command -v colcon >/dev/null 2>&1; then
  echo "[BLOCKED] colcon is not installed (missing python3-colcon-common-extensions)." >&2
  echo "          Authorize: sudo apt-get install -y python3-colcon-common-extensions" >&2
  exit 2
fi

cd "$WS_ROOT"
echo "Building ROS 2 workspace at $WS_ROOT ..."
colcon build --symlink-install --event-handlers console_direct+ 2>&1 | tee "$LOG_DIR/colcon_build.log"
