"""Pneumatic cylinder bore and rod-side effective area calculations."""

import math
from ..units import require_positive, require_non_negative


def piston_area_m2(bore_diameter_m: float) -> float:
    """Full bore piston area A_p = pi * d_p^2 / 4 [m^2]."""
    d = require_positive(bore_diameter_m, "bore_diameter_m")
    return 0.25 * math.pi * d * d


def rod_annular_area_m2(bore_diameter_m: float, rod_diameter_m: float) -> float:
    """Rod-side effective annular area A_a = A_p - pi * d_r^2 / 4 [m^2]."""
    d_p = require_positive(bore_diameter_m, "bore_diameter_m")
    d_r = require_non_negative(rod_diameter_m, "rod_diameter_m")
    if d_r >= d_p:
        raise ValueError(f"rod_diameter_m ({d_r}) must be < bore_diameter_m ({d_p})")
    return 0.25 * math.pi * (d_p * d_p - d_r * d_r)
