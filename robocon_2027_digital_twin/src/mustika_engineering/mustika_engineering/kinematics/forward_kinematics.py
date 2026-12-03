"""Planar SE(2) and general rigid-body forward kinematics utilities."""

import math
import numpy as np
from numpy.typing import NDArray
from ..units import require_finite, require_non_negative


def planar_se2_to_matrix(x_m: float, y_m: float, yaw_rad: float) -> NDArray[np.float64]:
    """Convert planar pose (x_m, y_m, yaw_rad) to 3x3 SE(2) homogeneous matrix."""
    x = require_finite(x_m, "x_m")
    y = require_finite(y_m, "y_m")
    th = require_finite(yaw_rad, "yaw_rad")
    c, s = math.cos(th), math.sin(th)
    return np.array([
        [c, -s, x],
        [s, c, y],
        [0.0, 0.0, 1.0],
    ], dtype=np.float64)


def integrate_planar_twist(
    pose_xyyaw: tuple[float, float, float],
    body_twist_vx_vy_wz: tuple[float, float, float],
    dt_s: float,
) -> tuple[float, float, float]:
    """Integrate body-frame twist (vx [m/s], vy [m/s], wz [rad/s]) over dt_s [s] using Euler step."""
    x, y, yaw = (require_finite(v, "pose") for v in pose_xyyaw)
    vx, vy, wz = (require_finite(v, "twist") for v in body_twist_vx_vy_wz)
    dt = require_non_negative(dt_s, "dt_s")
    c, s = math.cos(yaw), math.sin(yaw)
    x_next = x + (c * vx - s * vy) * dt
    y_next = y + (s * vx + c * vy) * dt
    yaw_next = yaw + wz * dt
    return (x_next, y_next, yaw_next)
