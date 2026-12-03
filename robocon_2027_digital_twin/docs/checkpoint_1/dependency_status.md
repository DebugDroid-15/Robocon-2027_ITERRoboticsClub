# Dependency Status — Checkpoint 1

Executed `./scripts/doctor.sh` in WSL2 `Ubuntu 24.04.4 LTS` (`exit 1`).

## Installed & Verified
- ROS 2 Jazzy (`/opt/ros/jazzy/setup.bash`, `ros2`)
- Gazebo Harmonic (`gz`, `Gazebo Sim 8.11.0`, `gz-physics7` with `dartsim`, `bullet`, `bullet-featherstone`, `tpe`)
- `ros-jazzy-ros-gz` (`1.0.22`), `ros-jazzy-ros-gz-bridge` (`1.0.22`)
- `ros-jazzy-ros2-control` (`4.45.2`), `ros-jazzy-ros2-controllers` (`4.40.1`)
- `python3` (`3.12.3`), `g++` (`13.3.0`), `cmake` (`3.28.3`), `git` (`2.43.0`)
- Python modules: `numpy`, `scipy`, `yaml`, `pytest`, `jsonschema`

## Missing (Not Installed — Awaiting Authorization)
- `python3-colcon-common-extensions` (`colcon`) — blocks `colcon build` and `rosidl` code generation for `mustika_interfaces`
- `python3-rosdep` (`rosdep`) — blocks automated dependency resolution
- `ros-jazzy-gz-ros2-control` — blocks Gazebo–`ros2_control` hardware interface in later checkpoints
