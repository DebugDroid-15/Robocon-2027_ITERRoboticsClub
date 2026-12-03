# Known Control Limitations — Checkpoint 7

1. `ros-jazzy-gz-ros2-control` and `colcon` are not installed; `ros2_control` `controller_manager` and compiled `mustika_interfaces` are blocked.
2. Control limits (`1.5 m/s`, `2.5 rad/s`) and watchdog timeouts (`0.5 s`, `1.0 s`, `2.0 s`) are provisional software defaults, not motor/driver specifications (`U03`).
3. Software E-stop is a simulation safety layer, not certified hardware safety equipment.
