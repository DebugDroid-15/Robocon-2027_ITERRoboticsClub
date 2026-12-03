"""Linear/angular acceleration and braking stopping distance calculations."""

from ..units import require_finite, require_positive, require_non_negative


def linear_acceleration(delta_v_m_s: float, delta_t_s: float) -> float:
    """Average linear acceleration a = dv / dt [m/s^2]."""
    return require_finite(delta_v_m_s, "delta_v_m_s") / require_positive(delta_t_s, "delta_t_s")


def angular_acceleration(delta_omega_rad_s: float, delta_t_s: float) -> float:
    """Average angular acceleration alpha = d_omega / dt [rad/s^2]."""
    return require_finite(delta_omega_rad_s, "delta_omega_rad_s") / require_positive(delta_t_s, "delta_t_s")


def stopping_distance_m(
    speed_m_s: float,
    reaction_delay_s: float,
    braking_decel_m_s2: float,
) -> float:
    """
    Stopping distance s = v * t_d + v^2 / (2 * a_br) [m].
    Assumes constant deceleration a_br > 0 after reaction/watchdog latency t_d >= 0.
    """
    v = require_non_negative(speed_m_s, "speed_m_s")
    td = require_non_negative(reaction_delay_s, "reaction_delay_s")
    abr = require_positive(braking_decel_m_s2, "braking_decel_m_s2")
    return v * td + (v * v) / (2.0 * abr)
