"""Robot-specific manipulator motion planning adapters for BR-27 and TR-27."""

from pathlib import Path
import sys

_CTRL_DIR = Path(__file__).resolve().parents[2] / "mustika_control"
if str(_CTRL_DIR) not in sys.path:
    sys.path.insert(0, str(_CTRL_DIR))

from mustika_control.interlocks import BR_JOINT_LIMITS, TR_JOINT_LIMITS


class ManipulatorPlanningError(ValueError):
    """Raised when a joint target violates limits or safety preconditions."""


class BR27ManipulatorPlanner:
    """Joint-space target validation and sequencing for BR-27 (provisional actuator specs)."""

    def validate_targets(self, targets: dict[str, float]) -> None:
        for j, val in targets.items():
            if j not in BR_JOINT_LIMITS:
                raise ManipulatorPlanningError(f"Unknown BR-27 joint: {j}")
            lo, hi = BR_JOINT_LIMITS[j]
            if val < lo - 1e-9 or val > hi + 1e-9:
                raise ManipulatorPlanningError(f"BR-27 {j}={val} outside [{lo}, {hi}]")

    def plan_pregrasp_sequence(self, lift_m: float = 0.20) -> list[dict[str, float]]:
        seq = [
            {"br_mast_joint": lift_m, "br_left_jaw_joint": 0.10, "br_right_jaw_joint": -0.10},
            {"br_reach_joint": -0.15},
        ]
        for step in seq:
            self.validate_targets(step)
        return seq

    def plan_grasp_sequence(self, object_class: str = "earth_block") -> dict[str, dict[str, float]]:
        pre_grasp = {"br_mast_joint": 0.20, "br_left_jaw_joint": 0.10, "br_right_jaw_joint": -0.10}
        grasp = {"br_mast_joint": 0.20, "br_left_jaw_joint": 0.02, "br_right_jaw_joint": -0.02}
        self.validate_targets(pre_grasp)
        self.validate_targets(grasp)
        return {"pre_grasp": pre_grasp, "grasp": grasp}

    def plan_release(self) -> dict[str, float]:
        rel = {"br_left_jaw_joint": 0.10, "br_right_jaw_joint": -0.10}
        self.validate_targets(rel)
        return rel


class TR27ManipulatorPlanner:
    """Joint-space target validation and sequencing for TR-27 (vacuum remains synthetic/provisional)."""

    def validate_targets(self, targets: dict[str, float]) -> None:
        for j, val in targets.items():
            if j not in TR_JOINT_LIMITS:
                raise ManipulatorPlanningError(f"Unknown TR-27 joint: {j}")
            lo, hi = TR_JOINT_LIMITS[j]
            if val < lo - 1e-9 or val > hi + 1e-9:
                raise ManipulatorPlanningError(f"TR-27 {j}={val} outside [{lo}, {hi}]")

    def plan_vacuum_pick_sequence(self) -> list[dict[str, float]]:
        seq = [
            {"tr_mast_joint": 0.15, "tr_boom_joint": -0.15},
            {"tr_vacuum_deploy_joint": -0.04},
        ]
        for step in seq:
            self.validate_targets(step)
        return seq

    def plan_grasp_sequence(self, object_class: str = "sky_block") -> dict[str, dict[str, float]]:
        pre_grasp = {"tr_mast_joint": 0.15, "tr_boom_joint": -0.15}
        grasp = {"tr_vacuum_deploy_joint": -0.04}
        self.validate_targets(pre_grasp)
        self.validate_targets(grasp)
        return {"pre_grasp": pre_grasp, "grasp": grasp}

    def plan_release(self) -> dict[str, float]:
        rel = {"tr_vacuum_deploy_joint": 0.0}
        self.validate_targets(rel)
        return rel
