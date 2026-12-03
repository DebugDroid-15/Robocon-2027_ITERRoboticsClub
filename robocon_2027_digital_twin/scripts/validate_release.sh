#!/usr/bin/env bash
set -euo pipefail

WS_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$WS_ROOT"

echo "=== MUSTIKA ROBOCON 2027 Release Validation (0.12.0-rc1) ==="
echo "Workspace: $WS_ROOT"

for dir in src schemas scripts docs release web_dashboard tests; do
  if [ ! -d "$dir" ]; then
    echo "[FAIL] Missing required directory: $dir"
    exit 1
  fi
done
echo "[OK] Required workspace directories present."

python3 --version
if [ -f /opt/ros/jazzy/setup.bash ]; then
  echo "[OK] ROS 2 Jazzy detected."
else
  echo "[WARN] ROS 2 Jazzy not detected at /opt/ros/jazzy/setup.bash"
fi

if command -v gz >/dev/null 2>&1; then
  echo "[OK] Gazebo CLI detected: $(command -v gz)"
else
  echo "[WARN] Gazebo CLI (gz) not detected."
fi

if command -v colcon >/dev/null 2>&1; then
  echo "[OK] Optional colcon detected."
else
  echo "[BLOCKED-OPTIONAL] colcon not installed (ament_cmake build skipped)."
fi

python3 scripts/verify_sources.py
python3 scripts/validate_schemas.py

echo "[OK] Release validation checks complete."
