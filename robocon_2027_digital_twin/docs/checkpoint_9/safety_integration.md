# Checkpoint 9 — Safety Integration

## 1. CP7 Control & Safety Wrapping (`AutonomySafetyAdapter`)
- Every autonomy velocity and manipulation command is wrapped in `RobotCommand(robot_id, source=CommandSource.AUTONOMY, ...)` and dispatched through CP7 `BR27ControlAdapter` or `TR27ControlAdapter`.
- Autonomy never bypasses CP7 `SafetySupervisor`, joint limits, or fault latches.

## 2. Emergency-Stop & Fault Behaviour
- If `supervisor.state` enters `ESTOP_ACTIVE`, `FAULT_LATCHED`, or `STOPPING`, or `faults.has_blocking_fault()` is true:
  1. `AutonomySafetyAdapter` immediately sends zero velocity `(0.0, 0.0, 0.0)` and returns `SAFETY_BLOCKED:<state>`.
  2. `MissionExecutor` transitions to `MissionState.SAFETY_ABORTED`.
  3. `arm_for_autonomy()` refuses to re-arm while estopped or fault-latched (`return False`).

## 3. Sensor Dropout Behaviour
- `MissionExecutor` monitors CP8 `SensorHealthMonitor`; when `odom` transitions to `STALE` or `LOST`, autonomy halts and transitions to `MissionState.SAFETY_ABORTED`.
