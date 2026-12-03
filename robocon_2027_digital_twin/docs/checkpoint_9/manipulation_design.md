# Checkpoint 9 — Manipulation Design

## 1. Perception-to-Approach (`ObjectApproachPlanner`)
- Consumes CP8 `ObjectDetection` (`position_cam_m`, `timestamp_s`, `object_class`).
- Rejects detections older than `max_detection_age_s` (`STALE`) or with non-finite/missing depth (`INVALID_DEPTH`).
- Transforms optical-frame coordinates (`+Z` forward, `+X` right, `+Y` down) to robot-base standoff pose at `standoff_distance_m`.

## 2. Robot-Specific Manipulator Planners
- **BR-27 (`BR27ManipulatorPlanner`):** Validates `br_mast_joint`, `br_reach_joint`, `br_left_jaw_joint`, `br_right_jaw_joint` against CP7 `BR_JOINT_LIMITS`. Provides `plan_pregrasp_sequence`, `plan_grasp_sequence`, and `plan_release`.
- **TR-27 (`TR27ManipulatorPlanner`):** Validates `tr_mast_joint`, `tr_boom_joint`, `tr_vacuum_deploy_joint` against CP7 `TR_JOINT_LIMITS`. Provides `plan_vacuum_pick_sequence`, `plan_grasp_sequence`, and `plan_release`. Vacuum suction remains synthetic/provisional.
