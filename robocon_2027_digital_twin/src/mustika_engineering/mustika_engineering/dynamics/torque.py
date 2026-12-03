"""Torque and rigid-body rotational inertia helpers."""

from ..units import require_finite, require_non_negative, require_positive


def torque_from_force_n_m(force_n: float, lever_arm_m: float) -> float:
    """Scalar torque tau = F * r [N*m] for perpendicular force."""
    return require_finite(force_n, "force_n") * require_non_negative(lever_arm_m, "lever_arm_m")


def angular_torque_n_m(inertia_kg_m2: float, alpha_rad_s2: float) -> float:
    """Pure-rotation Euler equation tau = I * alpha [N*m]."""
    return require_positive(inertia_kg_m2, "inertia_kg_m2") * require_finite(alpha_rad_s2, "alpha_rad_s2")


def rotational_inertia_solid_cylinder(mass_kg: float, radius_m: float) -> float:
    """Axial moment of inertia I_zz = 0.5 * m * r^2 [kg*m^2] of a solid uniform cylinder."""
    m = require_positive(mass_kg, "mass_kg")
    r = require_positive(radius_m, "radius_m")
    return 0.5 * m * r * r


def rotational_inertia_box(mass_kg: float, lx_m: float, ly_m: float, lz_m: float) -> tuple[float, float, float]:
    """Principal moments (Ixx, Iyy, Izz) [kg*m^2] for a solid uniform cuboid."""
    m = require_positive(mass_kg, "mass_kg")
    x = require_positive(lx_m, "lx_m")
    y = require_positive(ly_m, "ly_m")
    z = require_positive(lz_m, "lz_m")
    return (
        (1.0 / 12.0) * m * (y * y + z * z),
        (1.0 / 12.0) * m * (x * x + z * z),
        (1.0 / 12.0) * m * (x * x + y * y),
    )
