"""Planar SE(2) extraction and damped least-squares differential IK."""

import math
import numpy as np
from numpy.typing import ArrayLike, NDArray
from ..mathematics.matrices import as_matrix, SingularConfigurationError
from ..units import require_non_negative


def matrix_to_planar_se2(t_se2: ArrayLike) -> tuple[float, float, float]:
    """Extract (x_m, y_m, yaw_rad) from 3x3 SE(2) matrix."""
    mat = as_matrix(t_se2)
    if mat.shape != (3, 3):
        raise ValueError(f"Expected 3x3 SE(2) matrix, got {mat.shape}")
    return (float(mat[0, 2]), float(mat[1, 2]), math.atan2(float(mat[1, 0]), float(mat[0, 0])))


def damped_least_squares_ik(
    jacobian: ArrayLike,
    target_twist: ArrayLike,
    damping: float = 1e-4,
) -> NDArray[np.float64]:
    """Compute joint velocity dq = J^T (J J^T + lambda^2 I)^-1 dx."""
    j = as_matrix(jacobian)
    dx = np.asarray(target_twist, dtype=np.float64)
    if dx.ndim != 1 or dx.shape[0] != j.shape[0]:
        raise ValueError(f"Twist dim {dx.shape} does not match Jacobian rows {j.shape[0]}")
    lam = require_non_negative(damping, "damping")
    jjt = j @ j.T + (lam * lam) * np.eye(j.shape[0], dtype=np.float64)
    s = np.linalg.svd(jjt, compute_uv=False)
    if s[-1] <= 1e-12:
        raise SingularConfigurationError("Damped Jacobian is singular")
    return j.T @ np.linalg.solve(jjt, dx)
