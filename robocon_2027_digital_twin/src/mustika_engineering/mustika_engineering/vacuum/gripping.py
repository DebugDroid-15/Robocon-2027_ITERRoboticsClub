"""Vacuum gripping estimates distinguishing ideal, efficiency-adjusted, and measured."""

from dataclasses import dataclass
from .cup_force import multi_cup_ideal_force_n
from ..units import require_positive, require_unit_interval


@dataclass(frozen=True)
class VacuumGripEstimate:
    """Explicit separation of ideal theoretical force vs efficiency-adjusted estimate."""

    ideal_theoretical_force_n: float
    efficiency_adjusted_estimate_n: float
    efficiency_factor: float
    measured_gripping_force_n: float | None = None
    note: str = "Ideal/estimated values are NOT measured gripping capacity."


def estimate_vacuum_grip(
    cup_count: int,
    cup_diameter_m: float,
    pressure_differential_pa: float,
    efficiency_factor: float,
) -> VacuumGripEstimate:
    """Compute ideal and efficiency-adjusted vacuum holding force [N]."""
    eta = require_unit_interval(efficiency_factor, "efficiency_factor")
    f_ideal = multi_cup_ideal_force_n(cup_count, cup_diameter_m, pressure_differential_pa)
    return VacuumGripEstimate(
        ideal_theoretical_force_n=f_ideal,
        efficiency_adjusted_estimate_n=f_ideal * eta,
        efficiency_factor=eta,
    )


def vacuum_safety_factor(holding_force_n: float, payload_load_n: float) -> float:
    """Safety factor SF = F_holding / F_load (dimensionless)."""
    return require_positive(holding_force_n, "holding_force_n") / require_positive(payload_load_n, "payload_load_n")
