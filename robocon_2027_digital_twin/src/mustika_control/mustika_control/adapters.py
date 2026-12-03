"""Robot control adapters and backend abstraction (Checkpoint 7)."""

from abc import ABC, abstractmethod
from typing import Any

from .arbiter import CommandArbiter
from .faults import FaultManager
from .interlocks import check_br27_interlocks, check_tr27_interlocks
from .safety import SafetyState, SafetySupervisor, Watchdog
from .validation import CommandLimits, CommandSource, RobotCommand, validate_command


class ControlBackend(ABC):
    """Abstract actuation/feedback backend (native Gazebo today; ros2_control in future)."""

    @abstractmethod
    def apply_base_velocity(self, vx_m_s: float, vy_m_s: float, wz_rad_s: float) -> None: ...

    @abstractmethod
    def apply_joint_targets(self, joint_targets: dict[str, float]) -> None: ...

    @abstractmethod
    def apply_vacuum(self, active: bool) -> None: ...

    @abstractmethod
    def emergency_stop_zero(self) -> None: ...


class MockControlBackend(ControlBackend):
    """In-memory backend for deterministic unit and safety testing without Gazebo."""

    def __init__(self) -> None:
        self.last_twist: tuple[float, float, float] = (0.0, 0.0, 0.0)
        self.joint_targets: dict[str, float] = {}
        self.vacuum_active: bool = False
        self.estop_zero_calls: int = 0

    def apply_base_velocity(self, vx_m_s: float, vy_m_s: float, wz_rad_s: float) -> None:
        self.last_twist = (vx_m_s, vy_m_s, wz_rad_s)

    def apply_joint_targets(self, joint_targets: dict[str, float]) -> None:
        self.joint_targets.update(joint_targets)

    def apply_vacuum(self, active: bool) -> None:
        self.vacuum_active = active

    def emergency_stop_zero(self) -> None:
        self.last_twist = (0.0, 0.0, 0.0)
        self.vacuum_active = False
        self.estop_zero_calls += 1


class BaseRobotControlAdapter:
    """Shared validation + arbitration + safety + interlock pipeline for an isolated robot."""

    def __init__(
        self,
        robot_id: str,
        backend: ControlBackend,
        limits: CommandLimits | None = None,
    ) -> None:
        self.robot_id = robot_id
        self.namespace = f"/{robot_id}"
        self.backend = backend
        self.limits = limits or CommandLimits()
        self.faults = FaultManager(robot_id)
        self.supervisor = SafetySupervisor(robot_id, self.faults)
        self.arbiter = CommandArbiter(robot_id, self.limits.command_ttl_s)
        self.watchdog = Watchdog(robot_id, command_timeout_s=self.limits.command_ttl_s)
        self.diagnostics_log: list[str] = []
        self.current_joints: dict[str, float] = {}
        self.current_odom: dict[str, Any] = {"x_m": 0.0, "y_m": 0.0, "yaw_rad": 0.0, "vx_m_s": 0.0, "vy_m_s": 0.0, "wz_rad_s": 0.0}

    def arm(self, now_s: float) -> tuple[bool, str]:
        return self.supervisor.arm(now_s)

    def trigger_estop(self, now_s: float, reason: str = "e-stop triggered") -> None:
        self.supervisor.trigger_estop(now_s, reason)
        self.arbiter.clear()
        self.backend.emergency_stop_zero()

    def reset_safety(self, now_s: float, health_ok: bool = True) -> tuple[bool, str]:
        ok, msg = self.supervisor.reset_safety(now_s, health_ok=health_ok)
        if ok:
            self.backend.emergency_stop_zero()
        return ok, msg

    def _check_interlocks(self, cmd: RobotCommand, now_s: float) -> None:
        raise NotImplementedError

    def process_command(self, cmd: RobotCommand, now_s: float) -> tuple[bool, str]:
        validate_command(
            cmd=cmd,
            expected_robot_id=self.robot_id,
            now_s=now_s,
            limits=self.limits,
            is_armed=(self.supervisor.state == SafetyState.ARMED),
            estop_active=(self.supervisor.state == SafetyState.ESTOP_ACTIVE),
            blocking_fault=self.faults.has_blocking_fault(),
            diagnostics_log=self.diagnostics_log,
        )
        if cmd.source == CommandSource.ESTOP:
            self.trigger_estop(now_s, "ESTOP command received")
            return True, "estop_active"

        self._check_interlocks(cmd, now_s)
        accepted, reason = self.arbiter.submit(cmd, now_s)
        if not accepted:
            return False, reason

        self.watchdog.kick_command(now_s)
        self.backend.apply_base_velocity(cmd.vx_m_s, cmd.vy_m_s, cmd.wz_rad_s)
        if cmd.joint_targets:
            self.backend.apply_joint_targets(cmd.joint_targets)
            self.current_joints.update(cmd.joint_targets)
        if cmd.vacuum_active is not None:
            self.backend.apply_vacuum(cmd.vacuum_active)
        return True, "executed"


class BR27ControlAdapter(BaseRobotControlAdapter):
    """BR-27 specific adapter (omni wheel-axis config + BR interlocks)."""

    def __init__(self, backend: ControlBackend, wheel_axis_mode: str = "shaft_bore_candidate", limits: CommandLimits | None = None) -> None:
        super().__init__("br", backend, limits)
        self.wheel_axis_mode = wheel_axis_mode

    def _check_interlocks(self, cmd: RobotCommand, now_s: float) -> None:
        check_br27_interlocks(cmd, self.current_joints, now_s, self.faults)


class TR27ControlAdapter(BaseRobotControlAdapter):
    """TR-27 specific adapter (mecanum + vacuum + TR interlocks)."""

    def __init__(self, backend: ControlBackend, limits: CommandLimits | None = None) -> None:
        super().__init__("tr", backend, limits)

    def _check_interlocks(self, cmd: RobotCommand, now_s: float) -> None:
        check_tr27_interlocks(cmd, self.current_joints, now_s, self.faults)
