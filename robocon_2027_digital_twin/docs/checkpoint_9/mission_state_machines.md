# Checkpoint 9 — Mission, Pickup, Placement & Recovery State Machines

## 1. Mission State Machine (`MissionState`)
`IDLE -> PLANNING -> NAVIGATING -> APPROACHING -> MANIPULATING -> TRANSPORTING -> PLACING -> COMPLETE`
With explicit recovery/failure/safety exits:
- `RECOVERING` (bounded by `RecoveryManager`)
- `FAILED` (unrecoverable planning/navigation/manipulation failure)
- `SAFETY_ABORTED` (E-stop, CP7 blocking fault, or CP8 sensor dropout)

## 2. Pickup State Machine (`PickupState`)
`IDLE -> OBJECT_SEARCH -> OBJECT_DETECTED -> OBJECT_VALIDATION -> APPROACH_PLANNING -> APPROACHING -> FINAL_ALIGNMENT -> MANIPULATOR_PREPARATION -> GRASP_ATTEMPT -> GRASP_VERIFICATION -> PICKUP_COMPLETE`
Failure states: `OBJECT_LOST`, `APPROACH_FAILED`, `ALIGNMENT_FAILED`, `MANIPULATOR_TIMEOUT`, `GRASP_FAILED`, `SAFETY_ABORTED`.

## 3. Placement State Machine (`PlacementState`)
`IDLE -> TARGET_VALIDATION -> PLACEMENT_PLANNING -> NAVIGATION -> POSITION_ALIGNMENT -> MANIPULATOR_POSITIONING -> RELEASE_ATTEMPT -> RELEASE_VERIFICATION -> PLACEMENT_COMPLETE`
Failure states: `TARGET_UNREACHABLE`, `PLACEMENT_COLLISION`, `RELEASE_FAILED`, `OBJECT_STATE_UNCERTAIN`, `SAFETY_ABORTED`.

## 4. Bounded Recovery (`RecoveryManager`)
- `PATH_BLOCKED` / `DEVIATED`: up to `max_replan_attempts` (`REPLAN`), then `max_backoff_attempts` (`BACKOFF`), then `SAFE_ABORT`.
- `OBJECT_LOST` / `ALIGNMENT_FAILED` / `GRASP_FAILED`: up to `max_reacquire_attempts` (`REACQUIRE`), then `SAFE_ABORT`.
