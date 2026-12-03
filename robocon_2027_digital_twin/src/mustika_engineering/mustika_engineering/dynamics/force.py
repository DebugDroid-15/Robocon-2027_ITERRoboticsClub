"""Translational force, Coulomb friction, and incline gravity component."""

import math
from ..constants import STANDARD_GRAVITY_M_S2
from ..units import require_finite, require_non_negative, require_positive


def newton_second_law_force_n(mass_kg: float, accel_m_s2: float) -> float:
    """F = m * a [N] for constant mass_kg > 0."""
    return require_positive(mass_kg, "mass_kg") * require_finite(accel_m_s2, "accel_m_s2")


def friction_force_max_n(normal_force_n: float, mu_static: float) -> float:
    """Maximum static Coulomb friction F_max = mu * N [N]."""
    return require_non_negative(normal_force_n, "normal_force_n") * require_non_negative(mu_static, "mu_static")


def incline_gravity_force_n(
    mass_kg: float,
    incline_rad: float,
    g_m_s2: float = STANDARD_GRAVITY_M_S2,
) -> float:
    """Gravity component along slope: F_g = m * g * sin(theta) [N]."""
    m = require_positive(mass_kg, "mass_kg")
    th = require_finite(incline_rad, "incline_rad")
    g = require_positive(g_m_s2, "g_m_s2")
    return m * g * math.sin(th)
