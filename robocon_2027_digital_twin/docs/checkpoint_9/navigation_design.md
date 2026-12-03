# Checkpoint 9 — Navigation Design

## 1. World Representation & Costmap
- **Grid:** `OccupancyGrid2D` (`width_m`, `height_m`, `resolution_m`) with `mark_arena_boundaries()` marking perimeter walls.
- **Costmap:** `Costmap2D` applies circular obstacle inflation (`inflation_radius_m`) around sensor-derived obstacles (`update_from_sensor_obstacles`).

## 2. Global & Local Planning
- **Global Planner (`AStarGlobalPlanner`):** 8-connected A* search on `Costmap2D` with collinearity path simplification; raises `PlanningError` if start/goal is occupied or unreachable.
- **Local Planner (`DWALocalPlanner`):** Evaluates candidate `(vx, wz)` velocity pairs over a forward simulation horizon against `costmap.is_free_world()` and goal distance.
- **Trajectory Follower (`TrajectoryFollower`):** Advances waypoint index within `goal_tolerance_m`, detects `DEVIATED` (`dist > max_deviation_m`), `BLOCKED`, or `REACHED`.

## 3. Robot-Specific Kinematics
- **BR-27 (`BR27KinematicsAdapter`):** 4-wheel diagonal omni drive (`OmniDriveKinematics`), marked provisional due to U02 wheel-axis discrepancy.
- **TR-27 (`TR27KinematicsAdapter`):** 4-wheel mecanum AB drive (`MecanumDriveKinematics`), marked provisional in simulation due to CP6 DART isotropic friction limitation.
