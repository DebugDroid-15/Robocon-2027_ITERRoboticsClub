"""Numerical validation helpers for testing and tolerance checks."""

import numpy as np
from numpy.typing import ArrayLike


def is_finite_array(arr: ArrayLike) -> bool:
    """Return True if all elements are finite."""
    return bool(np.all(np.isfinite(np.asarray(arr, dtype=np.float64))))


def assert_close(actual: ArrayLike, expected: ArrayLike, rtol: float = 1e-8, atol: float = 1e-10) -> None:
    """Assert two arrays/scalars are elementwise close within rtol/atol."""
    a = np.asarray(actual, dtype=np.float64)
    b = np.asarray(expected, dtype=np.float64)
    if not np.allclose(a, b, rtol=rtol, atol=atol):
        diff = np.max(np.abs(a - b))
        raise AssertionError(f"Arrays not close (max diff={diff:.3e}): actual={a}, expected={b}")
