"""SE(3) homogeneous transformation matrices (4x4, SI metres and radians)."""

import numpy as np
from numpy.typing import ArrayLike, NDArray
from .rotations import validate_rotation_matrix
from .vectors import as_vector


def translation_matrix(xyz_m: ArrayLike) -> NDArray[np.float64]:
    """Create a pure 4x4 SE(3) translation matrix from [x, y, z] in metres."""
    t = as_vector(xyz_m, 3)
    mat = np.eye(4, dtype=np.float64)
    mat[:3, 3] = t
    return mat


def make_transform(rotation: ArrayLike, translation_m: ArrayLike) -> NDArray[np.float64]:
    """Construct 4x4 SE(3) matrix T_AB = [R_AB, p_AB; 0, 1]."""
    r = validate_rotation_matrix(rotation)
    t = as_vector(translation_m, 3)
    mat = np.eye(4, dtype=np.float64)
    mat[:3, :3] = r
    mat[:3, 3] = t
    return mat


def validate_transform(t: ArrayLike) -> NDArray[np.float64]:
    """Validate 4x4 SE(3) homogeneous transformation matrix."""
    mat = np.asarray(t, dtype=np.float64)
    if mat.shape != (4, 4) or not np.all(np.isfinite(mat)):
        raise ValueError(f"Expected finite 4x4 transform, got {mat.shape}")
    validate_rotation_matrix(mat[:3, :3])
    if not np.allclose(mat[3, :], [0.0, 0.0, 0.0, 1.0], atol=1e-9):
        raise ValueError(f"Bottom row of SE(3) matrix must be [0,0,0,1], got {mat[3, :]}")
    return mat


def invert_transform(t: ArrayLike) -> NDArray[np.float64]:
    """Compute exact SE(3) inverse: T^-1 = [R^T, -R^T p; 0, 1]."""
    mat = validate_transform(t)
    r_t = mat[:3, :3].T
    p = mat[:3, 3]
    inv = np.eye(4, dtype=np.float64)
    inv[:3, :3] = r_t
    inv[:3, 3] = -r_t @ p
    return inv


def compose_transforms(*transforms: ArrayLike) -> NDArray[np.float64]:
    """Compose transforms left-to-right: T_AC = T_AB @ T_BC."""
    res = np.eye(4, dtype=np.float64)
    for t in transforms:
        res = res @ validate_transform(t)
    return res


def transform_point(t_ab: ArrayLike, p_b_m: ArrayLike) -> NDArray[np.float64]:
    """Transform a 3D point p_B (metres) into frame A: p_A = R_AB p_B + t_AB."""
    mat = validate_transform(t_ab)
    p = as_vector(p_b_m, 3)
    return mat[:3, :3] @ p + mat[:3, 3]


def transform_vector(t_ab: ArrayLike, v_b: ArrayLike) -> NDArray[np.float64]:
    """Rotate a free 3D vector v_B into frame A (no translation): v_A = R_AB v_B."""
    mat = validate_transform(t_ab)
    v = as_vector(v_b, 3)
    return mat[:3, :3] @ v
