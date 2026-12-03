"""2D and 3D vector algebra utilities (SI / dimensionless)."""

import math
import numpy as np
from numpy.typing import ArrayLike, NDArray
from ..constants import SINGULAR_MATRIX_TOLERANCE


def as_vector(v: ArrayLike, expected_dim: int | None = None) -> NDArray[np.float64]:
    """Convert input to finite 1D float64 vector."""
    arr = np.asarray(v, dtype=np.float64)
    if arr.ndim != 1:
        raise ValueError(f"Expected 1D vector, got shape {arr.shape}")
    if not np.all(np.isfinite(arr)):
        raise ValueError("Vector contains non-finite values")
    if expected_dim is not None and arr.shape[0] != expected_dim:
        raise ValueError(f"Expected vector of length {expected_dim}, got {arr.shape[0]}")
    return arr


def norm(v: ArrayLike) -> float:
    """Euclidean norm of a vector."""
    return float(np.linalg.norm(as_vector(v)))


def normalize(v: ArrayLike, tol: float = SINGULAR_MATRIX_TOLERANCE) -> NDArray[np.float64]:
    """Return unit vector; raises ValueError if norm <= tol."""
    arr = as_vector(v)
    n = float(np.linalg.norm(arr))
    if n <= tol:
        raise ValueError(f"Cannot normalize zero-length vector (norm={n})")
    return arr / n


def dot(a: ArrayLike, b: ArrayLike) -> float:
    """Dot product of two equal-length vectors."""
    va, vb = as_vector(a), as_vector(b)
    if va.shape != vb.shape:
        raise ValueError(f"Vector dimension mismatch: {va.shape} vs {vb.shape}")
    return float(np.dot(va, vb))


def cross(a: ArrayLike, b: ArrayLike) -> NDArray[np.float64]:
    """3D cross product a x b."""
    va, vb = as_vector(a, 3), as_vector(b, 3)
    return np.cross(va, vb)


def angle_between_rad(a: ArrayLike, b: ArrayLike) -> float:
    """Angle in radians [0, pi] between two non-zero vectors."""
    ua = normalize(a)
    ub = normalize(b)
    cos_theta = float(np.clip(np.dot(ua, ub), -1.0, 1.0))
    return float(math.acos(cos_theta))
