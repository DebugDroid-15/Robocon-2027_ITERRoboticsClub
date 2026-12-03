# Environment Audit — Checkpoint 0

**Project:** ROBOCON 2027 — Virtual Robotics Engineering and Training Environment (`MUSTIKA BR-27` & `TR-27`)  
**Organization:** ITER Robotics Clubs (Robocon Team – 2027)  
**Audit Date:** 2026-11-28  
**Workspace Root Inspected:** `c:\3D Projects\AutoRobo` (references in `c:\3D Projects\AutoRobo\Robocon`)

## 1. Host & WSL2 Environment

| Component | Observed Value | Status |
|---|---|---|
| Host OS | Microsoft Windows 11 Home Insider Preview Single Language (Build 26320) | Verified |
| Host Memory | 16,024 MB RAM | Verified |
| GPU (Host) | NVIDIA GeForce RTX 2050 (4096 MiB, Driver 617.42) | Verified |
| Linux Runtime | WSL2 `Ubuntu-24.04` (`Ubuntu 24.04.4 LTS`, kernel `6.6.87.2-microsoft-standard-WSL2`) | Verified |
| WSLg / GPU Bridge | `DISPLAY=:0`, `WAYLAND_DISPLAY=wayland-0`, `/dev/dxg` present | Verified (OpenGL/GLX runtime not yet probed; `glxinfo` not installed) |
| Host Python | Python 3.11.0 | Verified |
| WSL2 Python | Python 3.12.3 | Verified |
| WSL2 C++ Compiler | `g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0` | Verified |
| WSL2 CMake | `cmake version 3.28.3` | Verified |
| WSL2 Git | `git version 2.43.0` | Verified |
| Host Node.js / npm | `v26.7.0` / `npm 11.19.0` | Verified |
| VS Code CLI | `code` not on Windows PATH or not detected in non-interactive shell | Unverified |

## 2. ROS 2 & Gazebo Stack (WSL2 Ubuntu 24.04)

| Component | Observed Package / Version | Status |
|---|---|---|
| ROS 2 Distro | `ROS_DISTRO=jazzy` (`/opt/ros/jazzy/setup.bash`) | Installed |
| Gazebo Sim | `Gazebo Sim, version 8.11.0` via `/opt/ros/jazzy/opt/gz_tools_vendor/bin/gz` (`gz-harmonic 1.0.0-1~noble`, `gz-sim8-cli 8.14.0-1~noble`) | Installed (vendor + OSRF packages both present; verify single PATH/ABI) |
| Physics Plugins (`gz-physics7`) | `dartsim`, `bullet`, `bullet-featherstone`, `tpe` (`7.6.0`) | Installed |
| `ros_gz` / Bridge | `ros-jazzy-ros-gz` `1.0.22-1noble`, `ros-jazzy-ros-gz-bridge` `1.0.22-1noble`, `ros-jazzy-ros-gz-sim` `1.0.22-1noble` | Installed |
| `ros2_control` / Controllers | `ros-jazzy-ros2-control` `4.45.2-1noble`, `ros-jazzy-ros2-controllers` `4.40.1-1noble`, `ros-jazzy-mecanum-drive-controller` `4.40.1-1noble`, `ros-jazzy-joint-trajectory-controller` `4.40.1-1noble` | Installed |
| `gz_ros2_control` | `ros-jazzy-gz-ros2-control` | **NOT INSTALLED** |
| Build & Dependency Tools | `python3-colcon-common-extensions`, `python3-rosdep` | **NOT INSTALLED** |
| Visualization & Description | `ros-jazzy-rviz2` `14.1.22`, `ros-jazzy-xacro` `2.1.1`, `ros-jazzy-robot-state-publisher` `3.3.4`, `ros-jazzy-tf2*` `0.36.21` | Installed |
| Recording | `ros-jazzy-rosbag2` `0.26.11`, `ros-jazzy-rosbag2-storage-mcap` `0.26.11` | Installed |

## 3. WSL2 Python Packages

| Package | Status |
|---|---|
| `numpy` | Installed (`1.26.4`) |
| `scipy` | Installed (`1.11.4`) |
| `pyyaml` | Installed (`6.0.1`) |
| `pytest` | Installed (`7.4.4`) |
| `jsonschema` | Installed (`4.10.3`) |
| `pandas`, `plotly`, `fastapi`, `uvicorn` | **MISSING** |

## 4. Key Findings

1. **Primary build target is WSL2 `Ubuntu-24.04`**, where ROS 2 Jazzy and Gazebo Harmonic are already installed.
2. **Three core ROS build/control packages are missing** (`python3-colcon-common-extensions`, `python3-rosdep`, `ros-jazzy-gz-ros2-control`), plus dashboard/analytics Python packages (`pandas`, `plotly`, `fastapi`, `uvicorn`). No packages were installed during Checkpoint 0 per authorization rules.
3. **Filesystem performance note:** For `colcon build`, building inside the Linux filesystem (or a dedicated Linux build/install path) while keeping source under `/mnt/c/3D Projects/AutoRobo`—or confirming workspace placement—should be decided before Checkpoint 1.
