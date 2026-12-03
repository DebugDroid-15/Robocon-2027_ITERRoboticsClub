"""Elevator lifting, holding, and power calculations."""

from ..constants import STANDARD_GRAVITY_M_S2
from ..units import require_non_negative, require_positive, require_unit_interval


def elevator_lifting_force_n(
    moving_mass_kg: float,
    accel_up_m_s2: float = 0.0,
    friction_n: float = 0.0,
    g_m_s2: float = STANDARD_GRAVITY_M_S2,
) -> float:
    """Required vertical lifting force F = m * (g + a) + F_friction [N]."""
    m = require_positive(moving_mass_kg, "moving_mass_kg")
    a = require_non_negative(accel_up_m_s2, "accel_up_m_s2")
    ff = require_non_negative(friction_n, "friction_n")
    g = require_positive(g_m_s2, "g_m_s2")
    return m * (g + a) + ff


def elevator_holding_force_n(
    moving_mass_kg: float,
    g_m_s2: float = STANDARD_GRAVITY_M_S2,
) -> float:
    """Static vertical holding force F_hold = m * g [N] (assumes zero static friction aid)."""
    return require_positive(moving_mass_kg, "moving_mass_kg") * require_positive(g_m_s2, "g_m_s2")


def elevator_lifting_power_w(
    lifting_force_n: float,
    lift_speed_m_s: float,
    efficiency: float = 1.0,
) -> float:
    """Input mechanical power P_in = (F_lift * v_lift) / eta [W]."""
    f = require_non_negative(lifting_force_n, "lifting_force_n")
    v = require_non_negative(lift_speed_m_s, "lift_speed_m_s")
    eta = require_unit_interval(efficiency, "efficiency")
    return (f * v) / eta
