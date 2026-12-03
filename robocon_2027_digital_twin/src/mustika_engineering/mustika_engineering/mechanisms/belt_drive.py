"""Belt and pulley drive kinematics and torque relationships."""

from ..units import require_finite, require_positive, require_unit_interval


def belt_linear_velocity_m_s(pulley_omega_rad_s: float, pitch_radius_m: float) -> float:
    """Belt linear speed v = omega * r_pitch [m/s]. Assumes no belt slip."""
    return require_finite(pulley_omega_rad_s, "pulley_omega_rad_s") * require_positive(pitch_radius_m, "pitch_radius_m")


def pulley_angular_velocity_rad_s(belt_velocity_m_s: float, pitch_radius_m: float) -> float:
    """Pulley angular velocity omega = v / r_pitch [rad/s]."""
    return require_finite(belt_velocity_m_s, "belt_velocity_m_s") / require_positive(pitch_radius_m, "pitch_radius_m")


def pulley_torque_n_m(
    belt_tension_diff_n: float,
    pitch_radius_m: float,
    efficiency: float = 1.0,
) -> float:
    """Required input pulley torque tau = (T_tight - T_slack) * r_pitch / eta [N*m]."""
    df = require_finite(belt_tension_diff_n, "belt_tension_diff_n")
    r = require_positive(pitch_radius_m, "pitch_radius_m")
    eta = require_unit_interval(efficiency, "efficiency")
    return (df * r) / eta


def transmission_ratio(driven_size: float, driver_size: float) -> float:
    """Gear/pulley ratio G = N_driven / N_driver (teeth or pitch diameter)."""
    return require_positive(driven_size, "driven_size") / require_positive(driver_size, "driver_size")
