# Initial Environment Assessment — Checkpoint 6

**Date:** 2026-11-28  
**Runtime:** WSL2 `Ubuntu 24.04.4 LTS`, ROS 2 Jazzy, Gazebo Harmonic `8.11.0`, `ros_gz 1.0.22`, GCC `13.3.0`, CMake `3.28.3`, Python `3.12.3`.

## 1. Confirmed Gazebo Harmonic Plugins (`/opt/ros/jazzy/opt/gz_sim_vendor/lib/gz-sim-8/plugins/`)
- **Physics & Contacts:** `gz-sim-physics-system` (`dartsim`, `bullet`, `bullet-featherstone`, `tpe` 7.6.0), `gz-sim-contact-system`
- **Joint & Drive Systems:** `gz-sim-joint-controller-system`, `gz-sim-joint-position-controller-system`, `gz-sim-joint-state-publisher-system`, `gz-sim-joint-trajectory-controller-system`, `gz-sim-mecanum-drive-system`, `gz-sim-odometry-publisher-system`, `gz-sim-apply-joint-force-system`, `gz-sim-apply-link-wrench-system`
- **Synthetic Attachment:** `gz-sim-detachable-joint-system`
- **ROS–Gazebo Interfaces:** `ros_gz_interfaces/msg/Contacts`, `Contact`, `EntityWrench`, `JointWrench`

## 2. Unavailable / Blocked Capabilities
- **Native Vacuum Gripper Plugin:** Not present in `gz-sim8`. Bench 6 uses `gz-sim-detachable-joint-system` + `gz-sim-contact-system` + `mustika_engineering.vacuum` analytical force/leakage checks, explicitly classified as **`TIER 1 — SYNTHETIC FIXTURE`**.
- **Anisotropic Friction (`mu2` / `fdir1`):** DART (`gz-physics7-dartsim`) does not guarantee ODE-style `mu2` anisotropic roller slip; Benchmarks 1 & 2 document this limitation and evaluate wheel contact / `mecanum-drive-system` / `shaft_bore_candidate` vs `cad_reported_z` transparently.
- **Custom C++ Plugin Compilation (`mustika_gz_systems`) & `gz_ros2_control`:** Blocked by missing `python3-colcon-common-extensions` (`colcon`) and `ros-jazzy-gz-ros2-control`.
