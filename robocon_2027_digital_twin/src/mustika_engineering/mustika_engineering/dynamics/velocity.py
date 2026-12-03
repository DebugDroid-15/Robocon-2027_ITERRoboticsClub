"""Linear and angular velocity relationships (no-slip assumptions)."""

from ..units import require_finite, require_positive


def linear_velocity_from_angular(omega_rad_s: float, radius_m: float) -> float:
    """Compute tangential speed v [m/s] = omega [rad/s] * radius [m]. Assumes no slip."""
    return require_finite(omega_rad_s, "omega_rad_s") * require_positive(radius_m, "radius_m")


def angular_velocity_from_linear(velocity_m_s: float, radius_m: float) -> float:
    """Compute angular velocity omega [rad/s] = v [m/s] / radius [m]. Assumes pure rolling."""
    return require_finite(velocity_m_s, "velocity_m_s") / require_positive(radius_m, "radius_m")
