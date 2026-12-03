"""Generic incline climbing force, traction, wheel torque, and static stability."""

from dataclasses import dataclass
import math
from ..constants import STANDARD_GRAVITY_M_S2
from ..units import require_finite, require_non_negative, require_positive


@dataclass(frozen=True)
class InclineClimbAnalysis:
    """Generic rigid-body incline climb screening results (SI units)."""

    incline_rad: float
    normal_force_n: float
    gravity_parallel_n: float
    max_traction_force_n: float
    required_wheel_torque_total_n_m: float
    traction_feasible: bool


def analyze_incline_climb(
    mass_kg: float,
    incline_rad: float,
    mu_static: float,
    wheel_radius_m: float,
    rolling_resistance_coeff: float = 0.0,
    g_m_s2: float = STANDARD_GRAVITY_M_S2,
) -> InclineClimbAnalysis:
    """
    Analyze quasi-static climb on a flat incline of angle theta [rad].
    Does NOT declare competition route legality or hardware capability.
    """
    m = require_positive(mass_kg, "mass_kg")
    th = require_finite(incline_rad, "incline_rad")
    if th < 0.0 or th >= math.pi / 2.0:
        raise ValueError(f"incline_rad must be in [0, pi/2), got {th}")
    mu = require_non_negative(mu_static, "mu_static")
    r = require_positive(wheel_radius_m, "wheel_radius_m")
    c_rr = require_non_negative(rolling_resistance_coeff, "rolling_resistance_coeff")
    g = require_positive(g_m_s2, "g_m_s2")

    n_force = m * g * math.cos(th)
    f_parallel = m * g * math.sin(th) + c_rr * n_force
    f_max = mu * n_force
    return InclineClimbAnalysis(
        incline_rad=th,
        normal_force_n=n_force,
        gravity_parallel_n=f_parallel,
        max_traction_force_n=f_max,
        required_wheel_torque_total_n_m=f_parallel * r,
        traction_feasible=(f_max >= f_parallel),
    )
