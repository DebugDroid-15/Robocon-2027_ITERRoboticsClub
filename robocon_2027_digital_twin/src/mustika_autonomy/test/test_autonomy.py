"""Comprehensive unit & integration tests for Checkpoint 9 (mustika_autonomy)."""

import json
import math
from pathlib import Path
import sys

import pytest

_PKG_ROOT = Path(__file__).resolve().parents[1]
_CTRL_DIR = _PKG_ROOT.parent / "mustika_control"
_SENS_DIR = _PKG_ROOT.parent / "mustika_sensors"
for p in (str(_PKG_ROOT), str(_CTRL_DIR), str(_SENS_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

from mustika_control.safety import SafetyState
from mustika_sensors.perception import ObjectDetection

from mustika_autonomy.costmap import Costmap2D
from mustika_autonomy.global_planner import AStarGlobalPlanner, PlanningError
from mustika_autonomy.local_planner import DWALocalPlanner
from mustika_autonomy.manipulator_planner import (
    BR27ManipulatorPlanner,
    ManipulatorPlanningError,
    TR27ManipulatorPlanner,
)
from mustika_autonomy.mission_executor import MissionExecutor, MissionState
from mustika_autonomy.object_approach import ObjectApproachPlanner
from mustika_autonomy.occupancy_grid import CellState, OccupancyGrid2D
from mustika_autonomy.pickup_manager import PickupState
from mustika_autonomy.placement_manager import PlacementState
from mustika_autonomy.recovery_manager import RecoveryAction, RecoveryManager
from mustika_autonomy.robot_kinematics import BR27KinematicsAdapter, TR27KinematicsAdapter
from mustika_autonomy.trajectory_follower import TrajectoryFollower


def test_occupancy_grid_and_costmap_inflation():
    grid = OccupancyGrid2D(width_m=6.0, height_m=6.0, resolution_m=0.2)
    grid.mark_arena_boundaries()
    costmap = Costmap2D(grid, inflation_radius_m=0.4)
    costmap.update_from_sensor_obstacles([(0.0, 0.0)])
    assert not costmap.is_free_world(0.0, 0.0)
    assert not costmap.is_free_world(0.2, 0.0)
    assert costmap.is_free_world(1.5, 1.5)


def test_astar_global_planner_avoids_obstacle_and_detects_unreachable():
    grid = OccupancyGrid2D(width_m=8.0, height_m=8.0, resolution_m=0.2)
    costmap = Costmap2D(grid, inflation_radius_m=0.2)
    costmap.update_from_sensor_obstacles([(0.0, y * 0.2) for y in range(-3, 4)])
    planner = AStarGlobalPlanner()
    path, path_len = planner.plan(costmap, (-1.5, 0.0), (1.5, 0.0))
    assert len(path) >= 2
    assert path_len >= 3.0
    assert math.hypot(path[0][0] - (-1.5), path[0][1] - 0.0) <= 0.25
    assert math.hypot(path[-1][0] - 1.5, path[-1][1] - 0.0) <= 0.25

    # Full wall across arena -> PlanningError
    costmap.update_from_sensor_obstacles([(0.0, y * 0.2) for y in range(-20, 21)])
    with pytest.raises(PlanningError):
        planner.plan(costmap, (-1.5, 0.0), (1.5, 0.0))


def test_dwa_local_planner_and_trajectory_follower():
    grid = OccupancyGrid2D(width_m=8.0, height_m=8.0, resolution_m=0.2)
    costmap = Costmap2D(grid, inflation_radius_m=0.2)
    costmap.rebuild()
    dwa = DWALocalPlanner(max_vx_m_s=0.8, max_wz_rad_s=1.5)
    follower = TrajectoryFollower(dwa, goal_tolerance_m=0.15)
    path = [(0.0, 0.0), (1.0, 0.0)]
    status, cmd = follower.step((0.0, 0.0, 0.0), 0.0, path, costmap)
    assert status == "MOVING"
    assert cmd[0] > 0.0


def test_kinematics_adapters_br27_and_tr27():
    br = BR27KinematicsAdapter()
    tr = TR27KinematicsAdapter()
    w_br = br.body_to_wheel_velocities(0.5, 0.2, 0.1)
    w_tr = tr.body_to_wheel_velocities(0.5, 0.0, 0.2)
    assert len(w_br) == 4 and len(w_tr) == 4
    vx, vy, wz = tr.wheel_to_body_velocity(w_tr)
    assert math.isclose(vx, 0.5, abs_tol=1e-3)
    assert math.isclose(wz, 0.2, abs_tol=1e-3)
    assert br.estimate_motion_capability()["drive_type"] == "diagonal_omni"
    assert tr.estimate_motion_capability()["drive_type"] == "mecanum_ab"


def test_object_approach_from_cp8_perception_and_stale_rejection():
    planner = ObjectApproachPlanner(max_detection_age_s=0.5, standoff_distance_m=0.45)
    det_valid = ObjectDetection(
        object_class="earth_block",
        confidence=0.9,
        bbox_xywh=(100, 100, 50, 50),
        centroid_px=(125.0, 125.0),
        position_cam_m=(0.0, 0.0, 1.0),
        frame_id="tr_camera_optical_frame",
        timestamp_s=10.0,
        method="synthetic_depth",
    )
    res = planner.compute_approach(det_valid, now_s=10.2)
    assert res.status == "VALID"
    assert math.isclose(res.standoff_pose_robot_m[0], 0.55, abs_tol=1e-4)

    res_stale = planner.compute_approach(det_valid, now_s=11.0)
    assert res_stale.status == "STALE"

    det_nan = ObjectDetection("sky_block", 0.8, (0, 0, 10, 10), (5, 5), (0.0, 0.0, float("nan")), "cam", 10.0, "depth")
    assert planner.compute_approach(det_nan, now_s=10.1).status == "INVALID_DEPTH"


def test_manipulator_planners_and_limit_rejection():
    br = BR27ManipulatorPlanner()
    tr = TR27ManipulatorPlanner()
    assert "pre_grasp" in br.plan_grasp_sequence("earth_block")
    assert "grasp" in tr.plan_grasp_sequence("sky_block")
    with pytest.raises(ManipulatorPlanningError):
        br.validate_targets({"br_mast_joint": 9.9})
    with pytest.raises(ManipulatorPlanningError):
        tr.validate_targets({"tr_vacuum_deploy_joint": -5.0})


def test_recovery_manager_bounded_retries():
    rec = RecoveryManager(max_replan_attempts=2, max_backoff_attempts=1, max_reacquire_attempts=1)
    assert rec.request_recovery("PATH_BLOCKED") == RecoveryAction.REPLAN
    assert rec.request_recovery("PATH_BLOCKED") == RecoveryAction.REPLAN
    assert rec.request_recovery("PATH_BLOCKED") == RecoveryAction.BACKOFF
    assert rec.request_recovery("PATH_BLOCKED") == RecoveryAction.SAFE_ABORT


def test_mission_executor_waypoint_and_dual_robot_isolation():
    br_exec = MissionExecutor("br27")
    tr_exec = MissionExecutor("tr27")
    assert br_exec.namespace == "/br/autonomy"
    assert tr_exec.namespace == "/tr/autonomy"
    assert br_exec.provenance.ground_truth_used is False

    m_tr = tr_exec.run_waypoint_mission("waypoint_navigation", (0.0, 0.0, 0.0), (1.2, 0.6), max_steps=120)
    assert m_tr.outcome == MissionState.COMPLETE.value
    assert m_tr.path_length_m > 1.0

    m_br = br_exec.run_waypoint_mission(
        "obstacle_avoidance",
        (-1.2, 0.0, 0.0),
        (1.2, 0.0),
        obstacles_xy_m=[(0.0, 0.0), (0.0, 0.2), (0.0, -0.2)],
        max_steps=400,
    )
    assert m_br.outcome == MissionState.COMPLETE.value


def test_pickup_and_placement_state_machines():
    ex = MissionExecutor("br27")
    assert ex.safety.arm_for_autonomy(1.0)
    det = ObjectDetection("earth_block", 0.92, (10, 10, 40, 40), (30, 30), (0.05, 0.0, 0.85), "cam", 1.1, "depth")
    assert ex.execute_pickup(det, now_s=1.2) == PickupState.PICKUP_COMPLETE
    assert ex.execute_placement((1.0, 0.5), now_s=1.5) == PlacementState.PLACEMENT_COMPLETE


def test_sensor_dropout_aborts_safely():
    ex = MissionExecutor("tr27")
    m = ex.run_waypoint_mission(
        "sensor_dropout_recovery",
        (0.0, 0.0, 0.0),
        (2.0, 0.0),
        sensor_dropout_at_step=3,
    )
    assert m.outcome == MissionState.SAFETY_ABORTED.value
    assert ex.last_cmd == (0.0, 0.0, 0.0)


def test_emergency_stop_during_active_autonomy_latches_and_cannot_rearm():
    ex = MissionExecutor("tr27")
    m = ex.run_waypoint_mission(
        "emergency_stop_during_autonomy",
        (0.0, 0.0, 0.0),
        (2.0, 0.0),
        estop_at_step=4,
    )
    assert m.outcome == MissionState.SAFETY_ABORTED.value
    assert m.estop_triggered is True
    assert ex.safety.safety_state == SafetyState.ESTOP_ACTIVE
    assert ex.last_cmd == (0.0, 0.0, 0.0)
    # Autonomy must never be able to re-arm over a latched E-stop
    assert ex.safety.arm_for_autonomy(10.0) is False


def test_all_11_scenario_configs_valid_json():
    scen_dir = _PKG_ROOT / "scenarios"
    files = sorted(scen_dir.glob("*.json"))
    assert len(files) == 11
    for f in files:
        data = json.loads(f.read_text(encoding="utf-8"))
        assert "scenario" in data
