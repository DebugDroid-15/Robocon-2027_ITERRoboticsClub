"""TR-27 provenance-aware mathematical adapter."""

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
from ..vacuum.gripping import estimate_vacuum_grip
from ..units import mm_to_m


def _default_repo_root() -> Path:
    return Path(__file__).resolve().parents[4]


class TR27Model:
    """Mathematical adapter for TR-27 (reads inventory & parameter registry)."""

    robot_id = "tr"

    def __init__(self, repo_root: Path | None = None) -> None:
        self.repo_root = repo_root or _default_repo_root()
        inv_path = self.repo_root / "data" / "inventory" / "tr" / "robot_inventory.yaml"
        reg_path = self.repo_root / "data" / "parameters" / "parameter_registry.yaml"
        self.inventory: dict[str, Any] = yaml.safe_load(inv_path.read_text(encoding="utf-8"))
        self.parameters = {
            k: v for k, v in index_parameters(load_parameter_registry(reg_path)).items()
            if v["robot_association"] == "tr"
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
                "generic_mecanum_kinematics_with_explicit_roller_signs",
            ],
            "blocked_capabilities": [
                "verified_mecanum_roller_geometry (CAD pattern failures at timeline 286/294 U02)",
                "mass_inertia_stability (TR_PHYSICAL_MASS_KG unresolved U01)",
                "verified_vacuum_retention (TR_VACUUM_EFFECTIVE_AREA_M2 & pump curve unresolved U05)",
                "competition_full_ramp_route (scenario policy only; rule clarification pending U07)",
            ],
            "unresolved_parameters": unresolved,
        }

    def get_physical_mass_kg(self) -> float:
        """Return verified physical mass or raise UnresolvedParameterError."""
        p = self.parameters["TR_PHYSICAL_MASS_KG"]
        if p["value"] is None:
            raise UnresolvedParameterError(
                "TR_PHYSICAL_MASS_KG is UNRESOLVED (CAD 97.0098 kg is diagnostic Steel-card only)."
            )
        return float(p["value"])

    def estimate_vacuum_holding(
        self,
        pressure_differential_pa: float | None = None,
        efficiency_factor: float | None = None,
    ) -> CalculationResult:
        """
        Estimate 4x 38mm cup holding force ONLY when user explicitly supplies delta_P and efficiency.
        Refuses to fabricate vacuum pressure or seal efficiency.
        """
        if pressure_differential_pa is None or efficiency_factor is None:
            raise UnresolvedParameterError(
                "TR-27 vacuum holding requires explicit pressure_differential_pa and efficiency_factor (U05 unresolved)."
            )
        est = estimate_vacuum_grip(
            cup_count=4,
            cup_diameter_m=0.038,
            pressure_differential_pa=pressure_differential_pa,
            efficiency_factor=efficiency_factor,
        )
        return CalculationResult(
            robot_id=self.robot_id,
            calculation_method="estimate_vacuum_grip(4x_38mm_nominal)",
            value={
                "ideal_theoretical_force_n": est.ideal_theoretical_force_n,
                "efficiency_adjusted_estimate_n": est.efficiency_adjusted_estimate_n,
                "measured_gripping_force_n": None,
            },
            unit="N",
            evidence_status="PROVISIONAL",
            evidence_tier=EVIDENCE_TIER_MAP["PROVISIONAL"],
            validity_status="provisional",
            input_parameters={
                "cup_count": 4,
                "nominal_cup_diameter_m": 0.038,
                "pressure_differential_pa": pressure_differential_pa,
                "efficiency_factor": efficiency_factor,
            },
            source_references=["IMPL_BRIEF Section 8.4 (nominal 4x 38mm)", "user_supplied_pressure_and_efficiency"],
            assumptions=["Nominal 38mm cup diameter used; actual effective seal area and leakage unresolved."],
            unresolved_inputs=["TR_VACUUM_EFFECTIVE_AREA_M2", "TR_VACUUM_PUMP_CURVE"],
        )
