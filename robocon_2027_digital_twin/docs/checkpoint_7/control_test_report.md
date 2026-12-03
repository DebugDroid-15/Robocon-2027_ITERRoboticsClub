# Control Test Report — Checkpoint 7

1. **Unit & Safety Tests (`src/mustika_control/test/test_control_and_safety.py`):**
   - `test_command_validation_rejects_invalid_and_disarmed`
   - `test_arbitration_priority_and_handover`
   - `test_estop_during_motion_and_safe_reset`
   - `test_watchdog_and_paused_sim_time`
   - `test_br_and_tr_interlocks_and_namespace_isolation`
2. **Live Gazebo + ROS 2 Probe (`control_test.launch.py`):** **PASS** (`DISARMED` -> `ARMED` -> `cmd_vel` -> `/tr/odom` -> `ESTOP_ACTIVE`).
3. **ROS Build (`colcon test`):** **BLOCKED** (`colcon` not installed).
