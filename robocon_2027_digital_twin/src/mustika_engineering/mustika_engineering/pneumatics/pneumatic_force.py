"""Pneumatic cylinder extension and retraction force calculations."""

from .cylinder import piston_area_m2, rod_annular_area_m2
from ..units import require_non_negative, require_unit_interval


def ideal_pneumatic_force_n(pressure_pa: float, area_m2: float) -> float:
    """Ideal pneumatic force F = P * A [N]."""
    return require_non_negative(pressure_pa, "pressure_pa") * require_non_negative(area_m2, "area_m2")


def cylinder_extension_force_n(
    gauge_pressure_pa: float,
    bore_diameter_m: float,
    efficiency: float = 1.0,
) -> float:
    """Efficiency-adjusted extension force F_ext = eta * P_gauge * A_piston [N]."""
    p = require_non_negative(gauge_pressure_pa, "gauge_pressure_pa")
    a_p = piston_area_m2(bore_diameter_m)
    eta = require_unit_interval(efficiency, "efficiency")
    return eta * p * a_p


def cylinder_retraction_force_n(
    gauge_pressure_pa: float,
    bore_diameter_m: float,
    rod_diameter_m: float,
    efficiency: float = 1.0,
) -> float:
    """Efficiency-adjusted retraction force F_ret = eta * P_gauge * (A_piston - A_rod) [N]."""
    p = require_non_negative(gauge_pressure_pa, "gauge_pressure_pa")
    a_a = rod_annular_area_m2(bore_diameter_m, rod_diameter_m)
    eta = require_unit_interval(efficiency, "efficiency")
    return eta * p * a_a
