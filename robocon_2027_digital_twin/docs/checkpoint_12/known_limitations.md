# Checkpoint 12 — Known Limitations

1. Official RoboCon 2027 Rulebook V1.1, Field Appendix V1.1, TEAM-BR, and TEAM-RATIONALE PDFs are missing (`OFFICIAL SCORING UNAVAILABLE`).
2. BR-27 wheel-axis discrepancy (U02) and provisional motor/actuator/friction/vacuum parameters remain unresolved.
3. `colcon`, `rosdep`, `ros-jazzy-gz-ros2-control`, and Nav2 are not installed (`colcon build`/`colcon test` `BLOCKED`).
4. Live `/tr/imu/data` and `/tr/lidar/scan` produced 0 samples in headless probes (`NOT VERIFIED`).
5. E-stop physical stopping distance/time is not measured in live Gazebo (`NOT MEASURED`).
6. Physical hardware validation (Level C) has not been performed (`NOT PERFORMED`).
