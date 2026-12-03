"""Robot-specific software safety interlocks for BR-27 and TR-27 (Checkpoint 7)."""

from .faults import FaultManager, FaultSeverity
from .validation import RobotCommand


class InterlockViolationError(RuntimeError):
    """Raised when a command violates a robot safety interlock."""


BR_JOINT_LIMITS: dict[str, tuple[float, float]] = {
    "br_mast_joint": (0.0, 0.340),
    "br_carriage_joint": (-0.018, 0.445),
    "br_reach_joint": (-0.185, 0.0),
    "br_wrist_joint": (0.0, 3.141592653589793),
    "br_left_jaw_joint": (0.0, 0.110),
    "br_right_jaw_joint": (-0.110, 0.0),
    "br_front_left_climb_joint": (0.0, 0.332),
    "br_front_right_climb_joint": (0.0, 0.332),
    "br_rear_mid_support_joint": (0.0, 0.175),
    "br_rear_lower_support_joint": (0.0, 0.175),
}

BR_CLIMB_JOINTS = {
    "br_front_left_climb_joint",
    "br_front_right_climb_joint",
    "br_rear_mid_support_joint",
    "br_rear_lower_support_joint",
}

TR_JOINT_LIMITS: dict[str, tuple[float, float]] = {
    "tr_mast_joint": (0.0, 0.415),
    "tr_carriage_joint": (-0.352, 0.040),
    "tr_boom_joint": (-0.200, 0.0),
    "tr_wrist_joint": (0.0, 3.141592653589793),
    "tr_vacuum_deploy_joint": (-0.044, 0.0),
    "tr_ball_quill_joint": (0.0, 0.080),
}


def check_br27_interlocks(
    cmd: RobotCommand,
    current_joints: dict[str, float],
    now_s: float,
    faults: FaultManager,
) -> None:
    """Enforce BR-27 joint limits, climb authorization, and high-lift/climb interlock."""
    for jname, target in cmd.joint_targets.items():
        if jname not in BR_JOINT_LIMITS:
            raise InterlockViolationError(f"Unknown BR-27 joint: {jname}")
        lo, hi = BR_JOINT_LIMITS[jname]
        if target < lo - 1e-9 or target > hi + 1e-9:
            faults.raise_fault("JOINT_LIMIT_VIOLATION", FaultSeverity.STOP, now_s, f"{jname}={target} outside [{lo}, {hi}]")
            raise InterlockViolationError(f"{jname}={target} outside [{lo}, {hi}]")

    climb_requested = any(j in BR_CLIMB_JOINTS and abs(v) > 1e-6 for j, v in cmd.joint_targets.items())
    if climb_requested and not cmd.climb_authorized:
        faults.raise_fault("CLIMBING_SAFETY_VIOLATION", FaultSeverity.CRITICAL, now_s, "climbing motion without climb_authorized=True")
        raise InterlockViolationError("climbing motion requires explicit climb_authorized=True")

    # High-lift + climb interlock (forbids combined mast/carriage extension with climb deployment)
    mast_pos = cmd.joint_targets.get("br_mast_joint", current_joints.get("br_mast_joint", 0.0))
    climb_deployed = climb_requested or any(current_joints.get(j, 0.0) > 0.02 for j in BR_CLIMB_JOINTS)
    if mast_pos > 0.15 and climb_deployed:
        faults.raise_fault("CLIMBING_SAFETY_VIOLATION", FaultSeverity.CRITICAL, now_s, "high-lift + climb interlock violated")
        raise InterlockViolationError("high-lift + climb interlock: cannot extend mast > 0.15 m while climbing")


def check_tr27_interlocks(
    cmd: RobotCommand,
    current_joints: dict[str, float],
    now_s: float,
    faults: FaultManager,
) -> None:
    """Enforce TR-27 joint limits and vacuum/quill separation interlocks."""
    for jname, target in cmd.joint_targets.items():
        if jname not in TR_JOINT_LIMITS:
            raise InterlockViolationError(f"Unknown TR-27 joint: {jname}")
        lo, hi = TR_JOINT_LIMITS[jname]
        if target < lo - 1e-9 or target > hi + 1e-9:
            faults.raise_fault("JOINT_LIMIT_VIOLATION", FaultSeverity.STOP, now_s, f"{jname}={target} outside [{lo}, {hi}]")
            raise InterlockViolationError(f"{jname}={target} outside [{lo}, {hi}]")

    # Conservative interlock: forbid simultaneous vacuum activation and ball quill deployment
    quill_pos = cmd.joint_targets.get("tr_ball_quill_joint", current_joints.get("tr_ball_quill_joint", 0.0))
    if cmd.vacuum_active is True and quill_pos > 0.02:
        faults.raise_fault("MANIPULATOR_INCONSISTENCY", FaultSeverity.STOP, now_s, "cannot activate vacuum while ball quill is deployed")
        raise InterlockViolationError("cannot activate vacuum while ball quill is deployed (> 0.02 m)")
