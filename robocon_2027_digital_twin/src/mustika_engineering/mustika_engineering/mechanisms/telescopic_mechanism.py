"""Telescopic extension kinematics and linear actuator force."""

from ..units import require_finite, require_non_negative, require_positive, require_unit_interval


def telescopic_kinematics(
    initial_pos_m: float,
    velocity_m_s: float,
    accel_m_s2: float,
    dt_s: float,
    min_limit_m: float,
    max_limit_m: float,
) -> tuple[float, float]:
    """
    Integrate 1-DOF telescopic extension over dt_s [s] with hard stop clamping.
    Returns (position_m, velocity_m_s).
    """
    x0 = require_finite(initial_pos_m, "initial_pos_m")
    v0 = require_finite(velocity_m_s, "velocity_m_s")
    a = require_finite(accel_m_s2, "accel_m_s2")
    dt = require_non_negative(dt_s, "dt_s")
    if min_limit_m > max_limit_m:
        raise ValueError("min_limit_m must be <= max_limit_m")
    x1 = x0 + v0 * dt + 0.5 * a * dt * dt
    v1 = v0 + a * dt
    if x1 <= min_limit_m:
        return (min_limit_m, 0.0)
    if x1 >= max_limit_m:
        return (max_limit_m, 0.0)
    return (x1, v1)


def linear_actuator_force_n(
    input_torque_n_m: float,
    pitch_or_radius_m: float,
    efficiency: float = 1.0,
) -> float:
    """Convert rotary actuator torque [N*m] to linear force [N] via effective radius/lead."""
    tau = require_finite(input_torque_n_m, "input_torque_n_m")
    r = require_positive(pitch_or_radius_m, "pitch_or_radius_m")
    eta = require_unit_interval(efficiency, "efficiency")
    return (tau / r) * eta
