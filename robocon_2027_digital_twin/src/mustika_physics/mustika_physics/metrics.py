"""Derived physics metrics with documented SI formulas."""

import math


def compute_wheel_slip_ratio(v_actual_m_s: float, wheel_omega_rad_s: float, wheel_radius_m: float) -> float:
    """
    Longitudinal wheel slip ratio: s = (omega * R - v_actual) / max(|omega * R|, eps).
    Returns 0.0 when both wheel and body are stationary.
    """
    v_wheel = wheel_omega_rad_s * wheel_radius_m
    denom = abs(v_wheel)
    if denom < 1e-6:
        return 0.0 if abs(v_actual_m_s) < 1e-6 else 1.0
    return (v_wheel - v_actual_m_s) / denom


def compute_displacement_m(p0_xyz: tuple[float, float, float], p1_xyz: tuple[float, float, float]) -> float:
    """Euclidean 3D displacement [m] between two poses."""
    return math.sqrt(sum((b - a) ** 2 for a, b in zip(p0_xyz, p1_xyz)))


def compute_real_time_factor(sim_elapsed_s: float, wall_elapsed_s: float) -> float:
    """RTF = sim_elapsed_s / wall_elapsed_s (dimensionless)."""
    if wall_elapsed_s <= 0.0:
        raise ValueError("wall_elapsed_s must be > 0")
    return sim_elapsed_s / wall_elapsed_s
