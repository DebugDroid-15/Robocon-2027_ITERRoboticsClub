"""SO(3) rotation matrices, intrinsic/extrinsic RPY (XYZ fixed / ZYX intrinsic), and quaternions (w, x, y, z)."""

import math
import numpy as np
from numpy.typing import ArrayLike, NDArray
from ..constants import DEFAULT_NUMERICAL_TOLERANCE


def validate_rotation_matrix(r: ArrayLike, tol: float = 1e-6) -> NDArray[np.float64]:
    """Validate that R is a 3x3 proper orthogonal matrix (R^T R = I, det(R) = +1)."""
    mat = np.asarray(r, dtype=np.float64)
    if mat.shape != (3, 3) or not np.all(np.isfinite(mat)):
        raise ValueError(f"Rotation matrix must be finite 3x3, got shape {mat.shape}")
    err = float(np.linalg.norm(mat.T @ mat - np.eye(3), ord="fro"))
    if err > tol:
        raise ValueError(f"Matrix is not orthogonal (Frobenius error={err:.3e})")
    det = float(np.linalg.det(mat))
    if abs(det - 1.0) > tol:
        raise ValueError(f"Rotation matrix must have det=+1, got {det:.6f}")
    return mat


def rpy_to_matrix(roll_rad: float, pitch_rad: float, yaw_rad: float) -> NDArray[np.float64]:
    """
    Convert Roll-Pitch-Yaw (extrinsic X-Y-Z / ROS URDF convention) in radians to 3x3 SO(3) matrix.
    R = Rz(yaw) @ Ry(pitch) @ Rx(roll).
    """
    cr, sr = math.cos(roll_rad), math.sin(roll_rad)
    cp, sp = math.cos(pitch_rad), math.sin(pitch_rad)
    cy, sy = math.cos(yaw_rad), math.sin(yaw_rad)
    return np.array([
        [cy * cp, cy * sp * sr - sy * cr, cy * sp * cr + sy * sr],
        [sy * cp, sy * sp * sr + cy * cr, sy * sp * cr - cy * sr],
        [-sp, cp * sr, cp * cr],
    ], dtype=np.float64)


def matrix_to_rpy(r: ArrayLike) -> tuple[float, float, float]:
    """Extract (roll_rad, pitch_rad, yaw_rad) in extrinsic X-Y-Z convention from 3x3 SO(3) matrix."""
    mat = validate_rotation_matrix(r)
    sy = -mat[2, 0]
    cp = math.sqrt(max(0.0, 1.0 - sy * sy))
    if cp > DEFAULT_NUMERICAL_TOLERANCE:
        roll = math.atan2(mat[2, 1], mat[2, 2])
        pitch = math.atan2(sy, cp)
        yaw = math.atan2(mat[1, 0], mat[0, 0])
    else:
        roll = math.atan2(-mat[1, 2], mat[1, 1])
        pitch = math.atan2(sy, cp)
        yaw = 0.0
    return (roll, pitch, yaw)


def quaternion_normalize(q: ArrayLike) -> NDArray[np.float64]:
    """Normalize quaternion [w, x, y, z]. Raises ValueError on zero norm."""
    arr = np.asarray(q, dtype=np.float64)
    if arr.shape != (4,) or not np.all(np.isfinite(arr)):
        raise ValueError(f"Quaternion must be finite 4-vector [w, x, y, z], got {arr.shape}")
    n = float(np.linalg.norm(arr))
    if n <= 1e-12:
        raise ValueError("Cannot normalize zero-norm quaternion")
    return arr / n


def quaternion_to_matrix(q: ArrayLike) -> NDArray[np.float64]:
    """Convert unit quaternion [w, x, y, z] to 3x3 SO(3) matrix."""
    w, x, y, z = quaternion_normalize(q)
    return np.array([
        [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
        [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)],
    ], dtype=np.float64)


def matrix_to_quaternion(r: ArrayLike) -> NDArray[np.float64]:
    """Convert 3x3 SO(3) matrix to unit quaternion [w, x, y, z] with w >= 0."""
    m = validate_rotation_matrix(r)
    tr = m[0, 0] + m[1, 1] + m[2, 2]
    if tr > 0.0:
        s = math.sqrt(tr + 1.0) * 2.0
        w = 0.25 * s
        x = (m[2, 1] - m[1, 2]) / s
        y = (m[0, 2] - m[2, 0]) / s
        z = (m[1, 0] - m[0, 1]) / s
    elif m[0, 0] > m[1, 1] and m[0, 0] > m[2, 2]:
        s = math.sqrt(1.0 + m[0, 0] - m[1, 1] - m[2, 2]) * 2.0
        w = (m[2, 1] - m[1, 2]) / s
        x = 0.25 * s
        y = (m[0, 1] + m[1, 0]) / s
        z = (m[0, 2] + m[2, 0]) / s
    elif m[1, 1] > m[2, 2]:
        s = math.sqrt(1.0 + m[1, 1] - m[0, 0] - m[2, 2]) * 2.0
        w = (m[0, 2] - m[2, 0]) / s
        x = (m[0, 1] + m[1, 0]) / s
        y = 0.25 * s
        z = (m[1, 2] + m[2, 1]) / s
    else:
        s = math.sqrt(1.0 + m[2, 2] - m[0, 0] - m[1, 1]) * 2.0
        w = (m[1, 0] - m[0, 1]) / s
        x = (m[0, 2] + m[2, 0]) / s
        y = (m[1, 2] + m[2, 1]) / s
        z = 0.25 * s
    q = quaternion_normalize([w, x, y, z])
    return -q if q[0] < 0.0 else q
