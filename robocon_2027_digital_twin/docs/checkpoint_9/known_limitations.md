# Checkpoint 9 — Known Limitations

1. **No Nav2 / `colcon` / `ros-jazzy-gz-ros2-control` Installed:** `mustika_autonomy` provides a self-contained pure-Python A* + DWA + mission executive tested via `pytest` and live ROS 2 / Gazebo probes rather than `nav2_bringup` or `colcon build`.
2. **Provisional Kinematics & Physics:** BR-27 diagonal omni axes remain provisional (U02 discrepancy), and TR-27 mecanum lateral motion in Gazebo Harmonic DART remains limited by isotropic friction (CP6).
3. **Synthetic Manipulation & Vacuum:** Grasp/release sequences command CP7 joint targets and synthetic vacuum flags; physical contact grasp dynamics are not claimed.
4. **Live Sensor Stream Coverage:** CP8 live Gazebo probes verified `/tr/camera/*` and `/tr/depth/*`, while `/tr/imu/data` and `/tr/lidar/scan` timed out in the 16 s probe window.
5. **Physical Hardware (Level C):** Not tested on physical BR-27 or TR-27 robots.
