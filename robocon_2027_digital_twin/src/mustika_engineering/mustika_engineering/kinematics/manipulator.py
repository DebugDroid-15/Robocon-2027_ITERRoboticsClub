"""Configurable serial manipulator joint-chain kinematics."""

from dataclasses import dataclass
import math
import numpy as np
from numpy.typing import ArrayLike, NDArray
from ..mathematics.rotations import rpy_to_matrix
from ..mathematics.transformations import make_transform, compose_transforms
from ..mathematics.vectors import normalize


@dataclass(frozen=True)
class JointSpec:
    """Single prismatic or revolute joint specification in SI units."""

    name: str
    joint_type: str  # "prismatic" or "revolute"
    origin_xyz_m: tuple[float, float, float]
    origin_rpy_rad: tuple[float, float, float]
    axis: tuple[float, float, float]
    lower_limit: float
    upper_limit: float

    def __post_init__(self) -> None:
        if self.joint_type not in ("prismatic", "revolute"):
            raise ValueError(f"Unsupported joint_type: {self.joint_type}")
        if self.lower_limit > self.upper_limit:
            raise ValueError(f"Invalid joint limits for {self.name}: {self.lower_limit} > {self.upper_limit}")
        normalize(self.axis)

    def transform(self, q: float) -> NDArray[np.float64]:
        """Compute 4x4 SE(3) transform across this joint at coordinate q [m or rad]."""
        if q < self.lower_limit - 1e-9 or q > self.upper_limit + 1e-9:
            raise ValueError(f"Joint {self.name} value {q} outside [{self.lower_limit}, {self.upper_limit}]")
        t_origin = make_transform(rpy_to_matrix(*self.origin_rpy_rad), self.origin_xyz_m)
        ax = normalize(self.axis)
        if self.joint_type == "prismatic":
            t_motion = make_transform(np.eye(3), ax * q)
        else:
            # Rodrigues formula
            k = np.array([
                [0.0, -ax[2], ax[1]],
                [ax[2], 0.0, -ax[0]],
                [-ax[1], ax[0], 0.0],
            ], dtype=np.float64)
            r_motion = np.eye(3) + math.sin(q) * k + (1.0 - math.cos(q)) * (k @ k)
            t_motion = make_transform(r_motion, [0.0, 0.0, 0.0])
        return compose_transforms(t_origin, t_motion)


class SerialChainKinematics:
    """Forward kinematics for an ordered list of JointSpec items."""

    def __init__(self, joints: list[JointSpec]) -> None:
        if not joints:
            raise ValueError("Joint chain must not be empty")
        self.joints = joints

    def forward_kinematics(self, q_values: ArrayLike) -> NDArray[np.float64]:
        """Compute 4x4 end-effector pose in chain base frame."""
        q_arr = np.asarray(q_values, dtype=np.float64)
        if q_arr.shape != (len(self.joints),):
            raise ValueError(f"Expected {len(self.joints)} joint values, got {q_arr.shape}")
        t = np.eye(4, dtype=np.float64)
        for jspec, q in zip(self.joints, q_arr):
            t = compose_transforms(t, jspec.transform(float(q)))
        return t
