# Checkpoint 12 — Reproducibility Guide

1. Enter WSL2 Ubuntu 24.04 at `C:\3D Projects\AutoRobo\robocon_2027_digital_twin`.
2. Run `./scripts/validate_release.sh` to check directories, Python 3.12, ROS 2 Jazzy, Gazebo Harmonic, source checksums, and JSON schemas.
3. Run `./scripts/test.sh` to execute the full 63-test regression suite.
4. Launch simulation directly via `ros2 launch src/mustika_bringup/launch/system.launch.py mode:=dual_robot`.
