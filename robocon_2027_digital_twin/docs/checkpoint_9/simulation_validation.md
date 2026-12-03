# Checkpoint 9 — Simulation Validation

## 1. Level A: Algorithm & Unit/Integration Validation
Executed via `./scripts/test.sh` in WSL2 Ubuntu 24.04 (`pytest`):
- **49 / 49** tests passed in `20.29s`, including **12 / 12** new Checkpoint 9 autonomy tests in `src/mustika_autonomy/test/test_autonomy.py`:
  - `test_occupancy_grid_and_costmap_inflation`
  - `test_astar_global_planner_avoids_obstacle_and_detects_unreachable`
  - `test_dwa_local_planner_and_trajectory_follower`
  - `test_kinematics_adapters_br27_and_tr27`
  - `test_object_approach_from_cp8_perception_and_stale_rejection`
  - `test_manipulator_planners_and_limit_rejection`
  - `test_recovery_manager_bounded_retries`
  - `test_mission_executor_waypoint_and_dual_robot_isolation` (TR-27 waypoint navigation & BR-27 obstacle avoidance, `/br/autonomy` and `/tr/autonomy`, `ground_truth_used == False`)
  - `test_pickup_and_placement_state_machines`
  - `test_sensor_dropout_aborts_safely`
  - `test_emergency_stop_during_active_autonomy_latches_and_cannot_rearm`
  - `test_all_11_scenario_configs_valid_json`

## 2. Level B: Live Gazebo Harmonic + ROS 2 Probe
Executed `ros2 launch src/mustika_autonomy/launch/mission_test.launch.py` (which includes `mustika_control/launch/control_test.launch.py`) in headless WSL2:
- **Observed ROS 2 / Gazebo Bridge Behaviour:**
  - `/tr/odom` bridged and received (`ODOM_SAMPLES_INITIAL=1`, `ODOM_SAMPLES_AFTER=41`, `INITIAL_ODOM=(0.0000, 0.0000)`, `MOVED_ODOM=(0.0000, 0.0000)` — `delta_x=0.0000` in this unpaused-time/bridge window without an active `ros2_control` diff-drive controller).
  - `/tr/estop` published (`std_msgs/msg/Bool: true`) and `MissionExecutor("tr27")` E-stop scenario verified: `ESTOP_OUTCOME=SAFETY_ABORTED`, `SAFETY_STATE=ESTOP_ACTIVE`, `LAST_CMD=(0.0, 0.0, 0.0)`.
  - `/tr/imu/data` (`IMU_SAMPLES=0`) and `/tr/lidar/scan` (`LIDAR_SAMPLES=0`) produced 0 samples in the `mission_test.launch.py` probe, consistent with CP8's sensor probe findings.

## 3. Level C: Physical Hardware Validation
- **Not Performed / Blocked:** No physical BR-27 or TR-27 hardware is present in this environment.
