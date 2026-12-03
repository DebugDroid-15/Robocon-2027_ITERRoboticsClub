# Checkpoint 9 — Autonomy Architecture

## 1. Overview
`mustika_autonomy` implements independent, safety-gated autonomous navigation, object approach, manipulation sequencing, bounded recovery, and mission execution for **MUSTIKA BR-27** (`/br/autonomy`) and **MUSTIKA TR-27** (`/tr/autonomy`).

## 2. Package Layout
- `mustika_autonomy/occupancy_grid.py` — 2D metric occupancy grid (`FREE`, `UNKNOWN`, `RESTRICTED`, `OCCUPIED`) with arena boundary enforcement.
- `mustika_autonomy/costmap.py` — Obstacle inflation layer (`Costmap2D`) updated from sensor-derived obstacles.
- `mustika_autonomy/global_planner.py` — 8-connected `AStarGlobalPlanner` with path simplification and `PlanningError` on unreachable goals.
- `mustika_autonomy/local_planner.py` — `DWALocalPlanner` sampling `(vx, wz)` commands against costmap clearance and goal progress.
- `mustika_autonomy/trajectory_follower.py` — `TrajectoryFollower` tracking global waypoints with deviation/blocked detection.
- `mustika_autonomy/robot_kinematics.py` — `BR27KinematicsAdapter` (diagonal omni) and `TR27KinematicsAdapter` (mecanum AB) wrapping `mustika_engineering`.
- `mustika_autonomy/object_approach.py` — `ObjectApproachPlanner` consuming CP8 `ObjectDetection` outputs (rejecting stale/invalid-depth detections).
- `mustika_autonomy/manipulator_planner.py` — `BR27ManipulatorPlanner` and `TR27ManipulatorPlanner` enforcing CP7 `BR_JOINT_LIMITS` / `TR_JOINT_LIMITS`.
- `mustika_autonomy/pickup_manager.py` & `placement_manager.py` — Explicit pickup and placement state machines.
- `mustika_autonomy/recovery_manager.py` — Strictly bounded `REPLAN`, `BACKOFF`, `REACQUIRE`, and `SAFE_ABORT` manager.
- `mustika_autonomy/safety_adapter.py` — `AutonomySafetyAdapter` routing all commands through CP7 `CommandSource.AUTONOMY`.
- `mustika_autonomy/mission_executor.py` — Top-level `MissionExecutor` integrating CP7 safety and CP8 perception/fusion.
- `mustika_autonomy/autonomy_metrics.py` & `provenance.py` — Metrics collection and zero-ground-truth provenance enforcement.
