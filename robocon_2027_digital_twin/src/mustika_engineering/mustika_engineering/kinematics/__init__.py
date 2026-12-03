"""Kinematics modules: planar/spatial FK/IK, configurable omni, mecanum, and manipulator chains."""

from .forward_kinematics import planar_se2_to_matrix, integrate_planar_twist
from .inverse_kinematics import matrix_to_planar_se2, damped_least_squares_ik
from .omni_wheel import OmniWheelConfig, OmniDriveKinematics
from .mecanum_wheel import MecanumWheelConfig, MecanumDriveKinematics
from .manipulator import JointSpec, SerialChainKinematics

__all__ = [
    "planar_se2_to_matrix",
    "integrate_planar_twist",
    "matrix_to_planar_se2",
    "damped_least_squares_ik",
    "OmniWheelConfig",
    "OmniDriveKinematics",
    "MecanumWheelConfig",
    "MecanumDriveKinematics",
    "JointSpec",
    "SerialChainKinematics",
]
