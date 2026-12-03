"""Circular suction cup area and ideal vacuum holding force calculations."""

import math
from ..constants import STANDARD_ATMOSPHERE_PA
from ..units import require_non_negative, require_positive


def circular_cup_area_m2(cup_diameter_m: float) -> float:
    """Circular suction-cup area A = pi * d^2 / 4 [m^2]."""
    d = require_positive(cup_diameter_m, "cup_diameter_m")
    return 0.25 * math.pi * d * d


def ideal_vacuum_force_n(pressure_differential_pa: float, effective_area_m2: float) -> float:
    """
    Ideal theoretical vacuum holding force F = delta_P * A [N].
    Note: delta_P = p_atm - p_cup must be in [0, p_atm].
    """
    dp = require_non_negative(pressure_differential_pa, "pressure_differential_pa")
    if dp > STANDARD_ATMOSPHERE_PA:
        raise ValueError(f"Vacuum differential {dp} Pa cannot exceed atmospheric {STANDARD_ATMOSPHERE_PA} Pa")
    area = require_non_negative(effective_area_m2, "effective_area_m2")
    return dp * area


def multi_cup_ideal_force_n(
    cup_count: int,
    cup_diameter_m: float,
    pressure_differential_pa: float,
) -> float:
    """Ideal combined theoretical force for N identical circular cups [N]."""
    if not isinstance(cup_count, int) or cup_count < 1:
        raise ValueError(f"cup_count must be integer >= 1, got {cup_count}")
    return float(cup_count) * ideal_vacuum_force_n(pressure_differential_pa, circular_cup_area_m2(cup_diameter_m))
