#!/usr/bin/env bash
set -uo pipefail

echo "============================================================"
echo " ROBOCON 2027 Digital Twin — Environment Doctor (WSL2)"
echo "============================================================"

MISSING=0

check_cmd() {
  local name="$1"
  local cmd="$2"
  if command -v "$cmd" >/dev/null 2>&1; then
    echo "[OK]      $name: $(command -v "$cmd")"
  else
    echo "[MISSING] $name ($cmd)"
    MISSING=$((MISSING + 1))
  fi
}

check_pkg() {
  local pkg="$1"
  if dpkg-query -W -f='${Status}' "$pkg" 2>/dev/null | grep -q "install ok installed"; then
    local ver
    ver=$(dpkg-query -W -f='${Version}' "$pkg")
    echo "[OK]      deb $pkg ($ver)"
  else
    echo "[MISSING] deb $pkg"
    MISSING=$((MISSING + 1))
  fi
}

echo "--- OS & Kernel ---"
grep -E '^(PRETTY_NAME|VERSION_ID)=' /etc/os-release || true
uname -r

echo "--- Compilers & Python ---"
check_cmd "Python3" python3
check_cmd "g++" g++
check_cmd "CMake" cmake
check_cmd "Git" git

echo "--- ROS 2 Jazzy & Gazebo Harmonic ---"
if [ -f /opt/ros/jazzy/setup.bash ]; then
  set +u
  # shellcheck disable=SC1091
  source /opt/ros/jazzy/setup.bash
  set -u
  echo "[OK]      ROS_DISTRO=$ROS_DISTRO"
else
  echo "[MISSING] /opt/ros/jazzy/setup.bash"
  MISSING=$((MISSING + 1))
fi

check_cmd "ros2" ros2
check_cmd "gz" gz
check_cmd "colcon" colcon
check_cmd "rosdep" rosdep

check_pkg "ros-jazzy-ros-gz"
check_pkg "ros-jazzy-ros-gz-bridge"
check_pkg "ros-jazzy-ros2-control"
check_pkg "ros-jazzy-ros2-controllers"
check_pkg "ros-jazzy-gz-ros2-control"
check_pkg "python3-colcon-common-extensions"
check_pkg "python3-rosdep"

echo "--- Python Modules ---"
for mod in numpy scipy yaml pytest jsonschema; do
  if python3 -c "import $mod" 2>/dev/null; then
    echo "[OK]      python:$mod"
  else
    echo "[MISSING] python:$mod"
    MISSING=$((MISSING + 1))
  fi
done

echo "============================================================"
if [ "$MISSING" -gt 0 ]; then
  echo "RESULT: FAILED ($MISSING mandatory dependencies missing)"
  exit 1
fi
echo "RESULT: ALL MANDATORY DEPENDENCIES PRESENT"
exit 0
