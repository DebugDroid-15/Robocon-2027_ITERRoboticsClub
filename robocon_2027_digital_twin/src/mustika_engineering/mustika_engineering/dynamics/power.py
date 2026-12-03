"""Mechanical power and energy calculations."""

from ..constants import STANDARD_GRAVITY_M_S2
from ..units import require_finite, require_positive


def mechanical_power_linear_w(force_n: float, velocity_m_s: float) -> float:
    """Instantaneous linear mechanical power P = F * v [W]."""
    return require_finite(force_n, "force_n") * require_finite(velocity_m_s, "velocity_m_s")


def mechanical_power_rotational_w(torque_n_m: float, omega_rad_s: float) -> float:
    """Instantaneous rotational mechanical power P = tau * omega [W]."""
    return require_finite(torque_n_m, "torque_n_m") * require_finite(omega_rad_s, "omega_rad_s")


def kinetic_energy_j(mass_kg: float, speed_m_s: float) -> float:
    """Translational kinetic energy KE = 0.5 * m * v^2 [J]."""
    m = require_positive(mass_kg, "mass_kg")
    v = require_finite(speed_m_s, "speed_m_s")
    return 0.5 * m * v * v


def potential_energy_j(
    mass_kg: float,
    height_m: float,
    g_m_s2: float = STANDARD_GRAVITY_M_S2,
) -> float:
    """Gravitational potential energy PE = m * g * h [J] relative to datum h=0."""
    m = require_positive(mass_kg, "mass_kg")
    h = require_finite(height_m, "height_m")
    g = require_positive(g_m_s2, "g_m_s2")
    return m * g * h
