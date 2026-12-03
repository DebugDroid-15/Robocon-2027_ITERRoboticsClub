"""MUSTIKA BR-27 provenance-aware mathematical adapter."""

from pathlib import Path
from typing import Any
import yaml
from ..provenance import (
    CalculationResult,
    EVIDENCE_TIER_MAP,
    UnresolvedParameterError,
    index_parameters,
    load_parameter_registry,
)
from ..mechanisms.jaw_mechanism import jaw_force_from_actuator_n
from ..units import mm_to_m


def _default_repo_root() -> Path:
    return Path(__file__).resolve().parents[4]


class BR27Model:
    """Mathematical adapter for MUSTIKA BR-27 (reads inventory & parameter registry)."""

    robot_id = "br"

    def __init__(self, repo_root: Path | None = None) -> None:
        self.repo_root = repo_root or _default_repo_root()
        inv_path = self.repo_root / "data" / "inventory" / "br" / "robot_inventory.yaml"
        reg_path = self.repo_root / "data" / "parameters" / "parameter_registry.yaml"
        self.inventory: dict[str, Any] = yaml.safe_load(inv_path.read_text(encoding="utf-8"))
        self.parameters = {
            k: v for k, v in index_parameters(load_parameter_registry(reg_path)).items()
            if v["robot_association"] == "br"
        }

    def get_model_status(self) -> dict[str, Any]:
        """Report usable CAD-derived geometry vs unresolved/blocked physical parameters."""
        unresolved = [
            pid for pid, p in self.parameters.items()
            if p["confidence"] == "UNRESOLVED" or p["value"] is None
        ]
        return {
            "robot_id": self.robot_id,
            "name": self.inventory["name"],
            "cad_revision": self.inventory["cad_source"]["live_revision"],
            "stowed_dimensions_m": {
                "length": mm_to_m(self.inventory["dimensions_stowed_mm"]["length"]),
                "width": mm_to_m(self.inventory["dimensions_stowed_mm"]["width"]),
                "height": mm_to_m(self.inventory["dimensions_stowed_mm"]["height"]),
            },
            "usable_capabilities": [
                "stowed_aabb_geometry",
                "native_joint_limits_reference",
                "generic_omni_kinematics_with_explicit_axes",
            ],
            "blocked_capabilities": [
                "verified_wheel_kinematics (wheel_axis_discrepancy U02)",
                "rated_drive_dynamics (BR_DRIVE_MOTOR_STALL_TORQUE_NM unresolved U03)",
                "mass_inertia_stability (BR_PHYSICAL_MASS_KG unresolved U01)",
                "jaw_clamp_force (16mm cylinder-to-jaw linkage ratio unresolved U04)",
                "elevator_and_climb_validation (belt/brake/climb actuators unresolved U04)",
            ],
            "unresolved_parameters": unresolved,
        }

    def get_physical_mass_kg(self) -> float:
        """Return verified physical mass or raise UnresolvedParameterError."""
        p = self.parameters["BR_PHYSICAL_MASS_KG"]
        if p["value"] is None:
            raise UnresolvedParameterError(
                "BR_PHYSICAL_MASS_KG is UNRESOLVED (CAD 106.2083 kg is diagnostic Steel-card only)."
            )
        return float(p["value"])

    def compute_jaw_force(
        self,
        actuator_force_n: float | None = None,
        linkage_ratio: float | None = None,
        efficiency: float = 1.0,
    ) -> CalculationResult:
        """Refuses unverified calculation when actuator force or linkage ratio is unresolved."""
        if actuator_force_n is None or linkage_ratio is None:
            raise UnresolvedParameterError(
                "BR-27 jaw force requires explicit actuator_force_n and linkage_ratio (U04 unresolved)."
            )
        f_jaw = jaw_force_from_actuator_n(actuator_force_n, linkage_ratio, efficiency)
        return CalculationResult(
            robot_id=self.robot_id,
            calculation_method="jaw_force_from_actuator_n",
            value=f_jaw,
            unit="N",
            evidence_status="PROVISIONAL",
            evidence_tier=EVIDENCE_TIER_MAP["PROVISIONAL"],
            validity_status="provisional",
            input_parameters={
                "actuator_force_n": actuator_force_n,
                "linkage_ratio": linkage_ratio,
                "efficiency": efficiency,
            },
            source_references=["user_supplied_explicit_inputs"],
            assumptions=["Quasi-static virtual work; no jaw pad compliance modeled."],
            unresolved_inputs=["BR_JAW_LINKAGE_RATIO", "BR_PNEUMATIC_OPERATING_PRESSURE"],
        )
