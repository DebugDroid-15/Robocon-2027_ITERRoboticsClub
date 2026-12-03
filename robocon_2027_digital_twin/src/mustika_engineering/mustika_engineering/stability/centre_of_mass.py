"""Weighted 2D and 3D centre-of-mass calculations."""

import numpy as np
from numpy.typing import ArrayLike, NDArray
from ..units import require_positive


def compute_com_2d(masses_kg: ArrayLike, positions_xy_m: ArrayLike) -> NDArray[np.float64]:
    """Compute weighted 2D centre of mass [x_m, y_m]."""
    m = np.asarray(masses_kg, dtype=np.float64)
    p = np.asarray(positions_xy_m, dtype=np.float64)
    if m.ndim != 1 or p.ndim != 2 or p.shape != (m.shape[0], 2):
        raise ValueError(f"Shape mismatch: masses {m.shape}, positions {p.shape}")
    if np.any(m <= 0.0) or not np.all(np.isfinite(m)) or not np.all(np.isfinite(p)):
        raise ValueError("All masses must be > 0 and all positions finite")
    total_m = require_positive(float(np.sum(m)), "total_mass_kg")
    return (m[:, None] * p).sum(axis=0) / total_m


def compute_com_3d(masses_kg: ArrayLike, positions_xyz_m: ArrayLike) -> NDArray[np.float64]:
    """Compute weighted 3D centre of mass [x_m, y_m, z_m]."""
    m = np.asarray(masses_kg, dtype=np.float64)
    p = np.asarray(positions_xyz_m, dtype=np.float64)
    if m.ndim != 1 or p.ndim != 2 or p.shape != (m.shape[0], 3):
        raise ValueError(f"Shape mismatch: masses {m.shape}, positions {p.shape}")
    if np.any(m <= 0.0) or not np.all(np.isfinite(m)) or not np.all(np.isfinite(p)):
        raise ValueError("All masses must be > 0 and all positions finite")
    total_m = require_positive(float(np.sum(m)), "total_mass_kg")
    return (m[:, None] * p).sum(axis=0) / total_m
