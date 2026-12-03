"""Matrix validation, conditioning, and singularity-safe linear algebra."""

import numpy as np
from numpy.typing import ArrayLike, NDArray
from ..constants import SINGULAR_MATRIX_TOLERANCE


class SingularConfigurationError(ArithmeticError):
    """Raised when a matrix or Jacobian is singular or rank-deficient."""


def as_matrix(m: ArrayLike) -> NDArray[np.float64]:
    """Convert input to finite 2D float64 matrix."""
    arr = np.asarray(m, dtype=np.float64)
    if arr.ndim != 2:
        raise ValueError(f"Expected 2D matrix, got shape {arr.shape}")
    if not np.all(np.isfinite(arr)):
        raise ValueError("Matrix contains non-finite values")
    return arr


def is_square(m: ArrayLike) -> bool:
    """Check whether a 2D matrix is square."""
    arr = as_matrix(m)
    return arr.shape[0] == arr.shape[1]


def condition_number(m: ArrayLike) -> float:
    """Compute 2-norm condition number of a matrix."""
    arr = as_matrix(m)
    return float(np.linalg.cond(arr))


def safe_solve(a: ArrayLike, b: ArrayLike, tol: float = SINGULAR_MATRIX_TOLERANCE) -> NDArray[np.float64]:
    """Solve Ax = b for square nonsingular A; raises SingularConfigurationError if singular."""
    mat = as_matrix(a)
    if mat.shape[0] != mat.shape[1]:
        raise ValueError(f"safe_solve requires square matrix, got {mat.shape}")
    s = np.linalg.svd(mat, compute_uv=False)
    if s.size == 0 or s[-1] <= tol:
        raise SingularConfigurationError(f"Matrix is singular (min singular value={s[-1] if s.size else 0.0})")
    return np.linalg.solve(mat, np.asarray(b, dtype=np.float64))


def pseudoinverse(m: ArrayLike, rcond: float = 1e-9, min_rank: int | None = None) -> NDArray[np.float64]:
    """Compute Moore-Penrose pseudoinverse with optional minimum rank check."""
    mat = as_matrix(m)
    s = np.linalg.svd(mat, compute_uv=False)
    rank = int(np.sum(s > rcond * (s[0] if s.size else 1.0)))
    if min_rank is not None and rank < min_rank:
        raise SingularConfigurationError(f"Rank-deficient matrix: rank={rank} < required {min_rank}")
    return np.linalg.pinv(mat, rcond=rcond)
