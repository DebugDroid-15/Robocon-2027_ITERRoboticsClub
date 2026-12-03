"""Core mathematical utilities (vectors, matrices, rotations, transformations, frames)."""

from .vectors import norm, normalize, dot, cross, angle_between_rad
from .matrices import is_square, condition_number, safe_solve, pseudoinverse
from .rotations import (
    validate_rotation_matrix,
    rpy_to_matrix,
    matrix_to_rpy,
    quaternion_normalize,
    quaternion_to_matrix,
    matrix_to_quaternion,
)
from .transformations import (
    translation_matrix,
    make_transform,
    invert_transform,
    compose_transforms,
    transform_point,
    transform_vector,
)
from .coordinate_frames import FrameTransform, FrameRegistry
from .numerical_validation import assert_close, is_finite_array

__all__ = [
    "norm", "normalize", "dot", "cross", "angle_between_rad",
    "is_square", "condition_number", "safe_solve", "pseudoinverse",
    "validate_rotation_matrix", "rpy_to_matrix", "matrix_to_rpy",
    "quaternion_normalize", "quaternion_to_matrix", "matrix_to_quaternion",
    "translation_matrix", "make_transform", "invert_transform",
    "compose_transforms", "transform_point", "transform_vector",
    "FrameTransform", "FrameRegistry",
    "assert_close", "is_finite_array",
]
