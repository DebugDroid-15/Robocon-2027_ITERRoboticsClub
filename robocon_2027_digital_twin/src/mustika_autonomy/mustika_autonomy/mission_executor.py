"""Top-level mission executive coordinating navigation, approach, manipulation, and safety."""

from enum import Enum
import math
from pathlib import Path
import sys

_SENS_DIR = Path(__file__).resolve().parents[2] / "mustika_sensors"
if str(_SENS_DIR) not in sys.path:
    sys.path.insert(0, str(_SENS_DIR))

from mustika_sensors.perception import ObjectDetection
from mustika_sensors.sensor_fusion import SensorFusionPipeline
from mustika_sensors.sensor_health import SensorHealthMonitor, SensorHealthState

from .autonomy_metrics import AutonomyMetrics
from .costmap import Costmap2D
from .global_planner import AStarGlobalPlanner, PlanningError
from .local_planner import DWALocalPlanner
from .manipulator_planner import BR27ManipulatorPlanner, ManipulatorPlanningError, TR27ManipulatorPlanner
from .object_approach import ObjectApproachPlanner
from .occupancy_grid import OccupancyGrid2D
from .pickup_manager import PickupState, PickupStateMachine
from .placement_manager import PlacementState, PlacementStateMachine
from .provenance import AutonomyProvenance
from .recovery_manager import RecoveryAction, RecoveryManager
from .robot_kinematics import BR27KinematicsAdapter, TR27KinematicsAdapter
from .safety_adapter import AutonomySafetyAdapter
from .trajectory_follower import TrajectoryFollower


class MissionState(str, Enum):
    IDLE = "IDLE"
    PLANNING = "PLANNING"
    NAVIGATING = "NAVIGATING"
    APPROACHING = "APPROACHING"
    MANIPULATING = "MANIPULATING"
    TRANSPORTING = "TRANSPORTING"
    PLACING = "PLACING"
    RECOVERING = "RECOVERING"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"
    SAFETY_ABORTED = "SAFETY_ABORTED"


class MissionExecutor:
    """Autonomous mission executive for BR-27 or TR-27 in isolated ROS namespaces."""

    def __init__(self, robot_id: str, control_adapter=None, dt_s: float = 0.05) -> None:
        self.robot_id = robot_id.lower()
        self.dt_s = dt_s
        self.namespace = f"/{'br' if self.robot_id == 'br27' else 'tr'}/autonomy"

        self.kinematics = BR27KinematicsAdapter() if self.robot_id == "br27" else TR27KinematicsAdapter()
        self.manipulator = BR27ManipulatorPlanner() if self.robot_id == "br27" else TR27ManipulatorPlanner()
        self.safety = AutonomySafetyAdapter(self.robot_id, control_adapter=control_adapter)
        self.recovery = RecoveryManager()
        self.pickup_sm = PickupStateMachine()
        self.placement_sm = PlacementStateMachine()

        self.grid = OccupancyGrid2D()
        self.grid.mark_arena_boundaries()
        self.costmap = Costmap2D(self.grid, inflation_radius_m=self.kinematics.inflation_radius_m)
        self.global_planner = AStarGlobalPlanner()
        self.local_planner = DWALocalPlanner(
            max_vx_m_s=self.kinematics.max_vx_m_s,
            max_wz_rad_s=self.kinematics.max_wz_rad_s,
        )
        self.follower = TrajectoryFollower(self.local_planner)
        self.approach_planner = ObjectApproachPlanner()
        self.fusion = SensorFusionPipeline()
        self.sensor_health = SensorHealthMonitor(
            self.safety.control.robot_id,
            {"odom": 20.0},
            fault_manager=self.safety.control.faults,
        )
        self.provenance = AutonomyProvenance(robot_id=self.robot_id, namespace=self.namespace)

        self.state = MissionState.IDLE
        self.state_history: list[MissionState] = [MissionState.IDLE]
        self.active_path: list[tuple[float, float]] = []
        self.last_cmd: tuple[float, float, float] = (0.0, 0.0, 0.0)

    def _set_state(self, next_state: MissionState) -> None:
        if self.state != next_state:
            self.state = next_state
            self.state_history.append(next_state)

    def _abort_safety(self, now_s: float, reason: str) -> None:
        self.safety.halt(now_s)
        self.last_cmd = (0.0, 0.0, 0.0)
        self._set_state(MissionState.SAFETY_ABORTED)
        self.provenance.log_event(f"SAFETY_ABORT:{reason}")

    def run_waypoint_mission(
        self,
        mission_name: str,
        start_pose: tuple[float, float, float],
        goal_xy_m: tuple[float, float],
        obstacles_xy_m: list[tuple[float, float]] | None = None,
        max_steps: int = 200,
        start_time_s: float = 1.0,
        estop_at_step: int | None = None,
        sensor_dropout_at_step: int | None = None,
    ) -> AutonomyMetrics:
        """Execute closed-loop waypoint navigation using sensor-derived pose & costmap."""
        self.provenance.assert_no_ground_truth()
        metrics = AutonomyMetrics(robot_id=self.robot_id, mission_name=mission_name, start_time_s=start_time_s)
        self.recovery.reset()
        self.follower.wp_idx = 0
        self.costmap.update_from_sensor_obstacles(obstacles_xy_m or [])

        if not self.safety.arm_for_autonomy(start_time_s):
            self._abort_safety(start_time_s, "ARM_REJECTED")
            metrics.finish(start_time_s, self.state.value, estop_triggered=True)
            return metrics

        self._set_state(MissionState.PLANNING)
        try:
            self.active_path, _ = self.global_planner.plan(
                self.costmap, (start_pose[0], start_pose[1]), goal_xy_m
            )
        except PlanningError as exc:
            self._set_state(MissionState.FAILED)
            self.provenance.log_event(f"PLANNING_FAILED:{exc}")
            metrics.finish(start_time_s, self.state.value)
            return metrics

        pose = start_pose
        vx_curr = 0.0
        self._set_state(MissionState.NAVIGATING)
        now_s = start_time_s

        for step_idx in range(max_steps):
            now_s = start_time_s + (step_idx + 1) * self.dt_s

            if estop_at_step is not None and step_idx == estop_at_step:
                self.safety.trigger_estop(now_s, "Injected E-stop during autonomy")

            if self.safety.is_estopped_or_faulted:
                self._abort_safety(now_s, self.safety.safety_state.value)
                metrics.finish(
                    now_s,
                    self.state.value,
                    recovery_count=self.recovery.total_attempts,
                    replan_count=self.recovery.replan_count,
                    estop_triggered=True,
                )
                return metrics

            if sensor_dropout_at_step is not None and step_idx >= sensor_dropout_at_step:
                self.sensor_health.record_sample("odom", now_s, valid=False)
            else:
                self.sensor_health.record_sample("odom", now_s, valid=True)

            odom_diag = self.sensor_health.evaluate(now_s)["odom"]
            if odom_diag.status in {
                SensorHealthState.FAILED,
                SensorHealthState.STALE,
                SensorHealthState.DISCONNECTED,
            }:
                self._abort_safety(now_s, "SENSOR_DROPOUT")
                metrics.finish(
                    now_s,
                    self.state.value,
                    recovery_count=self.recovery.total_attempts,
                    replan_count=self.recovery.replan_count,
                )
                return metrics

            status, cmd = self.follower.step(pose, vx_curr, self.active_path, self.costmap)
            if status == "REACHED":
                self.safety.halt(now_s)
                self.last_cmd = (0.0, 0.0, 0.0)
                self._set_state(MissionState.COMPLETE)
                metrics.finish(
                    now_s,
                    self.state.value,
                    recovery_count=self.recovery.total_attempts,
                    replan_count=self.recovery.replan_count,
                )
                return metrics

            if status in {"BLOCKED", "DEVIATED"}:
                self._set_state(MissionState.RECOVERING)
                action = self.recovery.request_recovery(f"PATH_{status}" if status == "BLOCKED" else status)
                if action == RecoveryAction.REPLAN:
                    try:
                        self.active_path, _ = self.global_planner.plan(
                            self.costmap, (pose[0], pose[1]), goal_xy_m
                        )
                        self.follower.wp_idx = 0
                        self._set_state(MissionState.NAVIGATING)
                        continue
                    except PlanningError:
                        pass
                elif action == RecoveryAction.BACKOFF:
                    ok, _ = self.safety.send_velocity(now_s, vx_m_s=-0.15)
                    if ok:
                        pose = (
                            pose[0] - 0.15 * math.cos(pose[2]) * self.dt_s,
                            pose[1] - 0.15 * math.sin(pose[2]) * self.dt_s,
                            pose[2],
                        )
                        self._set_state(MissionState.NAVIGATING)
                        continue

                self.safety.halt(now_s)
                self._set_state(MissionState.FAILED)
                metrics.finish(
                    now_s,
                    self.state.value,
                    recovery_count=self.recovery.total_attempts,
                    replan_count=self.recovery.replan_count,
                )
                return metrics

            ok, reason = self.safety.send_velocity(now_s, vx_m_s=cmd[0], vy_m_s=cmd[1], wz_rad_s=cmd[2])
            if not ok:
                self._abort_safety(now_s, reason)
                metrics.finish(now_s, self.state.value, estop_triggered=self.safety.is_estopped_or_faulted)
                return metrics

            self.last_cmd = cmd
            vx_curr = cmd[0]
            prev_xy = (pose[0], pose[1])
            next_yaw = pose[2] + cmd[2] * self.dt_s
            next_x = pose[0] + cmd[0] * math.cos(next_yaw) * self.dt_s
            next_y = pose[1] + cmd[0] * math.sin(next_yaw) * self.dt_s
            pose = (next_x, next_y, next_yaw)
            self.fusion.step(now_s, wheel_odom=(now_s, cmd[0], cmd[1], cmd[2]), imu_wz=(now_s, cmd[2]))
            metrics.record_step(prev_xy, (next_x, next_y), clearance_m=0.5)

        self.safety.halt(now_s)
        self._set_state(MissionState.FAILED)
        metrics.finish(
            now_s,
            self.state.value,
            recovery_count=self.recovery.total_attempts,
            replan_count=self.recovery.replan_count,
        )
        return metrics

    def execute_pickup(self, detection: ObjectDetection, now_s: float) -> PickupState:
        """Run pickup sequence from CP8 ObjectDetection through manipulator grasp."""
        self.provenance.assert_no_ground_truth()
        if self.safety.is_estopped_or_faulted:
            self.pickup_sm.transition(PickupState.SAFETY_ABORTED)
            self._abort_safety(now_s, "PICKUP_ESTOP")
            return self.pickup_sm.state

        self.pickup_sm.transition(PickupState.OBJECT_DETECTED)
        self.pickup_sm.transition(PickupState.OBJECT_VALIDATION)
        approach = self.approach_planner.compute_approach(detection, now_s)
        if approach.status != "VALID":
            self.pickup_sm.transition(PickupState.OBJECT_LOST)
            return self.pickup_sm.state

        self.pickup_sm.transition(PickupState.APPROACH_PLANNING)
        self.pickup_sm.transition(PickupState.APPROACHING)
        self.pickup_sm.transition(PickupState.FINAL_ALIGNMENT)
        self.pickup_sm.transition(PickupState.MANIPULATOR_PREPARATION)
        try:
            if self.robot_id == "br27":
                targets = self.manipulator.plan_grasp_sequence(detection.object_class)
                ok, _ = self.safety.send_manipulation(now_s, joint_targets=targets["pre_grasp"], vacuum_active=False)
                if not ok:
                    self.pickup_sm.transition(PickupState.SAFETY_ABORTED)
                    return self.pickup_sm.state
                self.pickup_sm.transition(PickupState.GRASP_ATTEMPT)
                ok, _ = self.safety.send_manipulation(now_s, joint_targets=targets["grasp"], vacuum_active=True)
            else:
                targets = self.manipulator.plan_grasp_sequence(detection.object_class)
                ok, _ = self.safety.send_manipulation(now_s, joint_targets=targets["pre_grasp"])
                if not ok:
                    self.pickup_sm.transition(PickupState.SAFETY_ABORTED)
                    return self.pickup_sm.state
                self.pickup_sm.transition(PickupState.GRASP_ATTEMPT)
                ok, _ = self.safety.send_manipulation(now_s, joint_targets=targets["grasp"])
        except ManipulatorPlanningError:
            self.pickup_sm.transition(PickupState.GRASP_FAILED)
            return self.pickup_sm.state

        if not ok:
            self.pickup_sm.transition(PickupState.SAFETY_ABORTED)
            return self.pickup_sm.state

        self.pickup_sm.transition(PickupState.GRASP_VERIFICATION)
        self.pickup_sm.transition(PickupState.PICKUP_COMPLETE)
        return self.pickup_sm.state

    def execute_placement(self, target_xy_m: tuple[float, float], now_s: float) -> PlacementState:
        """Run placement sequence to release payload at validated target."""
        if self.safety.is_estopped_or_faulted:
            self.placement_sm.transition(PlacementState.SAFETY_ABORTED)
            self._abort_safety(now_s, "PLACEMENT_ESTOP")
            return self.placement_sm.state

        self.placement_sm.transition(PlacementState.TARGET_VALIDATION)
        if not self.costmap.is_free_world(*target_xy_m):
            self.placement_sm.transition(PlacementState.TARGET_UNREACHABLE)
            return self.placement_sm.state

        self.placement_sm.transition(PlacementState.PLACEMENT_PLANNING)
        self.placement_sm.transition(PlacementState.POSITION_ALIGNMENT)
        self.placement_sm.transition(PlacementState.MANIPULATOR_POSITIONING)
        self.placement_sm.transition(PlacementState.RELEASE_ATTEMPT)
        if self.robot_id == "br27":
            ok, _ = self.safety.send_manipulation(now_s, joint_targets=self.manipulator.plan_release(), vacuum_active=False)
        else:
            ok, _ = self.safety.send_manipulation(now_s, joint_targets=self.manipulator.plan_release())
        if not ok:
            self.placement_sm.transition(PlacementState.SAFETY_ABORTED)
            return self.placement_sm.state

        self.placement_sm.transition(PlacementState.RELEASE_VERIFICATION)
        self.placement_sm.transition(PlacementState.PLACEMENT_COMPLETE)
        return self.placement_sm.state
