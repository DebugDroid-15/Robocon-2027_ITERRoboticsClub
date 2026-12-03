"""Command validation before arbitration (Checkpoint 7)."""

from dataclasses import dataclass, field
from enum import Enum
import math


class CommandSource(str, Enum):
    ESTOP = "ESTOP"
    SAFETY_SUPERVISOR = "SAFETY_SUPERVISOR"
    AUTONOMY = "AUTONOMY"
    TELEOP = "TELEOP"
    TEST_DIAGNOSTIC = "TEST_DIAGNOSTIC"


class CommandValidationError(ValueError):
    """Raised when a robot command fails validation."""


@dataclass(frozen=True)
class RobotCommand:
    robot_id: str
    source: CommandSource
    timestamp_s: float
    vx_m_s: float = 0.0
    vy_m_s: float = 0.0
    wz_rad_s: float = 0.0
    joint_targets: dict[str, float] = field(default_factory=dict)
    vacuum_active: bool | None = None
    climb_authorized: bool = False
    mode: str = "NORMAL"


@dataclass(frozen=True)
class CommandLimits:
    max_linear_vel_m_s: float = 1.5
    max_angular_vel_rad_s: float = 2.5
    command_ttl_s: float = 0.5


def validate_command(
    cmd: RobotCommand,
    expected_robot_id: str,
    now_s: float,
    limits: CommandLimits,
    is_armed: bool,
    estop_active: bool,
    blocking_fault: bool,
    diagnostics_log: list[str],
) -> None:
    """Validate command values, freshness, limits, and safety state. Logs every rejection."""

    def _reject(reason: str) -> None:
        diagnostics_log.append(f"[{expected_robot_id}] REJECTED ({cmd.source.value}): {reason}")
        raise CommandValidationError(reason)

    if cmd.robot_id != expected_robot_id:
        _reject(f"robot_id mismatch: got '{cmd.robot_id}', expected '{expected_robot_id}'")
    if not isinstance(cmd.source, CommandSource):
        _reject(f"unknown command source: {cmd.source}")
    if cmd.mode not in ("NORMAL", "CLIMB", "RECOVERY"):
        _reject(f"invalid command mode: {cmd.mode}")

    for name, val in [("timestamp_s", cmd.timestamp_s), ("vx_m_s", cmd.vx_m_s), ("vy_m_s", cmd.vy_m_s), ("wz_rad_s", cmd.wz_rad_s)]:
        if not math.isfinite(val):
            _reject(f"non-finite {name}: {val}")
    for jname, jval in cmd.joint_targets.items():
        if not math.isfinite(jval):
            _reject(f"non-finite joint target {jname}: {jval}")

    if (now_s - cmd.timestamp_s) > limits.command_ttl_s or cmd.timestamp_s > now_s + 0.1:
        _reject(f"stale or future timestamp {cmd.timestamp_s} vs now {now_s}")

    # Safety-state gates (ESTOP/SAFETY_SUPERVISOR zero-stop commands are always allowed to pass validation)
    if cmd.source not in (CommandSource.ESTOP, CommandSource.SAFETY_SUPERVISOR):
        if estop_active:
            _reject("command received during active emergency stop")
        if blocking_fault:
            _reject("command received while blocking fault is latched")
        if not is_armed:
            _reject("command received while disarmed")

    if abs(cmd.vx_m_s) > limits.max_linear_vel_m_s or abs(cmd.vy_m_s) > limits.max_linear_vel_m_s:
        _reject(f"linear velocity ({cmd.vx_m_s}, {cmd.vy_m_s}) exceeds limit {limits.max_linear_vel_m_s}")
    if abs(cmd.wz_rad_s) > limits.max_angular_vel_rad_s:
        _reject(f"angular velocity {cmd.wz_rad_s} exceeds limit {limits.max_angular_vel_rad_s}")
