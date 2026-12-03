# Dependency Compatibility Report — Checkpoint 0

## 1. Verified Compatibility Matrix (WSL2 Ubuntu 24.04)

| Layer | Target in Brief | Installed on System | Compatibility Assessment |
|---|---|---|---|
| OS | Ubuntu 24.04 LTS | Ubuntu 24.04.4 LTS (WSL2) | **Compatible** |
| ROS 2 | ROS 2 Jazzy Jalisco | `jazzy` (`/opt/ros/jazzy`) | **Compatible** |
| Gazebo | Gazebo Harmonic | `gz-sim8` (`8.11.0` vendor / `8.14.0` CLI) + `gz-harmonic 1.0.0` | **Compatible**, but dual vendor + OSRF packages exist; lock PATH to `/opt/ros/jazzy` vendor stack to prevent ABI mismatch |
| ROS–Gazebo Bridge | `ros_gz` / `ros_gz_bridge` | `1.0.22-1noble` | **Compatible** with Jazzy + Harmonic |
| `ros2_control` | `ros2_control` + `ros2_controllers` | `4.45.2` / `4.40.1` (`mecanum_drive_controller`, `joint_trajectory_controller` present) | **Compatible** |
| `gz_ros2_control` | `gz_ros2_control` (Jazzy) | **NOT INSTALLED** | **Action Required**: install `ros-jazzy-gz-ros2-control` |
| Build & Deps | `colcon`, `rosdep` | **NOT INSTALLED** | **Action Required**: install `python3-colcon-common-extensions`, `python3-rosdep` |
| Physics Engines | `gz-physics7` | `dartsim`, `bullet`, `bullet-featherstone`, `tpe` (`7.6.0`) | **Installed**; must probe anisotropic friction (`mu2`/`fdir1`) in Checkpoint 1/2 before choosing engine |
| Python Core | Python 3.12 | Python 3.12.3 (`numpy 1.26.4`, `scipy 1.11.4`, `pyyaml 6.0.1`, `pytest 7.4.4`, `jsonschema 4.10.3`) | **Compatible** |
| Python Analytics/API | `pandas`, `plotly`, `fastapi`, `uvicorn` | **NOT INSTALLED** | **Action Required** (for Phase 10/12; not blocking Checkpoint 1–2 math) |
| Frontend | React / TypeScript / Three.js | Node `v26.7.0`, npm `11.19.0` on Windows host | **Compatible** (for Phase 10) |
| WSLg GPU Rendering | Gazebo GUI / RViz2 | `/dev/dxg` present, `DISPLAY=:0`, `WAYLAND_DISPLAY=wayland-0` | **Needs runtime smoke test** (`glxinfo` / `gz sim` GUI check) |

## 2. ABI & Version Hygiene Rules

1. **No Gazebo Classic**: Do not install or reference `gazebo_ros_pkgs` or Classic `<plugin>` tags.
2. **Single `gz` ABI**: Use the ROS 2 Jazzy `ros_gz` (`1.0.22`) + `gz_ros2_control` packages from the Ubuntu Noble ROS apt repo.
3. **System Python Isolation**: Keep ROS 2 Python nodes on system Python 3.12 (`/usr/bin/python3`) so `rclpy`, `rosbag2_py`, and `ament` bindings remain ABI-clean.
