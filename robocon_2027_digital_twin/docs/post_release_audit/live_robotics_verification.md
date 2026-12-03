# PRAS-01 — Live Robotics Verification

1. **Dual-Robot Startup (`system.launch.py mode:=dual_robot`):**
   - Startup time: `10051 ms`; `/clock` samples in initial 4 s window: `0` (not yet publishing in that window); shutdown cleanup: `DUAL_ORPHANS=0`.
2. **TR-27 Control Reproduction (`control_test.launch.py`):**
   - `/tr/gz/cmd_vel` (`linear.x = 0.5`): `TR_ODOM_COUNT=21`, `TR_JS_COUNT=20`, `X0=0.0000`, `X1=-0.8390`, `DELTA_X=-0.8390 m` (reproducing negative-X displacement under positive `linear.x` due to model/drive sign orientation); `CTRL_ORPHANS=0`.
3. **BR-27 Independent Verification:** Verified via `test_br27_description.py`, `test_control_and_safety.py`, and `test_autonomy.py` (`LEVEL A`); live Gazebo BR-27 displacement `NOT VERIFIED` (provisional U02 wheel-axis discrepancy).
4. **Sensors:** RGB & Depth 320×240 verified in CP8; live `/tr/imu/data` and `/tr/lidar/scan` remain `NOT VERIFIED`.
5. **Safety & E-Stop:** `DISARMED` default, command validation, fault latching, and autonomy E-stop (`SAFETY_ABORTED` + `ESTOP_ACTIVE`) verified; physical stopping distance `NOT MEASURED`.
6. **Live Autonomous Navigation:** Level A closed-loop navigation verified; live Gazebo end-to-end autonomous displacement remains `NOT VERIFIED` (CP9 live probe recorded `delta_x=0.0000` when publishing to `/tr/cmd_vel` without bridging to `/tr/gz/cmd_vel`).
