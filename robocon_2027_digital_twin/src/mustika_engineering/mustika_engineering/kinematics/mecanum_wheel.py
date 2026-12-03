"""Configurable 4-wheel mecanum-drive kinematics (REP-103: X fwd, Y left, Z up)."""

from dataclasses import dataclass
import numpy as np
from numpy.typing import ArrayLike, NDArray
from ..mathematics.matrices import pseudoinverse, condition_number
from ..units import require_positive, require_finite


@dataclass(frozen=True)
class MecanumWheelConfig:
    """Configuration for a mecanum wheel with explicit roller sign (+1 or -1)."""

    name: str
    position_xy_m: tuple[float, float]
    wheel_radius_m: float
    roller_sign: float  # +1: FL/RR (45 deg), -1: FR/RL (-45 deg) in standard X-pattern

    def __post_init__(self) -> None:
        require_positive(self.wheel_radius_m, f"{self.name}.wheel_radius_m")
        if self.roller_sign not in (-1.0, 1.0):
            raise ValueError(f"{self.name}.roller_sign must be +1.0 or -1.0")


class MecanumDriveKinematics:
    """
    Configurable 4-wheel mecanum kinematics.
    For standard X-pattern (FL, FR, RL, RR) with roller_sign s_i in {+1, -1}:
      omega_i = (1 / R_i) * (vx - s_i * vy - (x_i * s_i + y_i) * wz)
    For rectangular symmetric layout (x = +/-lx, y = +/-ly) with FL/RR s=+1, FR/RL s=-1:
      FL (+lx, +ly, +1): (vx - vy - (lx + ly)*wz) / R
      FR (+lx, -ly, -1): (vx + vy + (lx + ly)*wz) / R
      RL (-lx, +ly, -1): (vx + vy - (lx + ly)*wz) / R
      RR (-lx, -ly, +1): (vx - vy + (lx + ly)*wz) / R
    """

    def __init__(self, wheels: list[MecanumWheelConfig]) -> None:
        if len(wheels) != 4:
            raise ValueError(f"Expected 4 wheels, got {len(wheels)}")
        self.wheels = wheels
        rows = []
        for w in wheels:
            rx = require_finite(w.position_xy_m[0], f"{w.name}.x_m")
            ry = require_finite(w.position_xy_m[1], f"{w.name}.y_m")
            r = w.wheel_radius_m
            s = w.roller_sign
            rows.append([1.0 / r, -s / r, -(rx * s + ry) / r])
        self._j = np.array(rows, dtype=np.float64)
        self._j_pinv = pseudoinverse(self._j, min_rank=3)

    @property
    def jacobian(self) -> NDArray[np.float64]:
        return self._j.copy()

    @property
    def condition_number(self) -> float:
        return condition_number(self._j)

    def inverse_kinematics(self, vx_m_s: float, vy_m_s: float, wz_rad_s: float) -> NDArray[np.float64]:
        """Compute wheel angular velocities [rad/s] in configured wheel order."""
        xi = np.array([
            require_finite(vx_m_s, "vx_m_s"),
            require_finite(vy_m_s, "vy_m_s"),
            require_finite(wz_rad_s, "wz_rad_s"),
        ], dtype=np.float64)
        return self._j @ xi

    def forward_kinematics(self, wheel_omega_rad_s: ArrayLike) -> tuple[float, float, float]:
        """Reconstruct body twist (vx [m/s], vy [m/s], wz [rad/s]) from wheel speeds [rad/s]."""
        w_arr = np.asarray(wheel_omega_rad_s, dtype=np.float64)
        if w_arr.shape != (4,) or not np.all(np.isfinite(w_arr)):
            raise ValueError("Expected finite 4-vector of wheel angular velocities [rad/s]")
        xi = self._j_pinv @ w_arr
        return (float(xi[0]), float(xi[1]), float(xi[2]))

    @classmethod
    def from_dimensions(
        cls,
        wheelbase_m: float,
        track_width_m: float,
        wheel_radius_m: float,
    ) -> "MecanumDriveKinematics":
        """Create standard symmetric X-pattern mecanum model in order (FL, FR, RL, RR)."""
        lx = require_positive(wheelbase_m, "wheelbase_m") / 2.0
        ly = require_positive(track_width_m, "track_width_m") / 2.0
        configs = [
            MecanumWheelConfig("FL", (+lx, +ly), wheel_radius_m, roller_sign=+1.0),
            MecanumWheelConfig("FR", (+lx, -ly), wheel_radius_m, roller_sign=-1.0),
            MecanumWheelConfig("RL", (-lx, +ly), wheel_radius_m, roller_sign=-1.0),
            MecanumWheelConfig("RR", (-lx, -ly), wheel_radius_m, roller_sign=+1.0),
        ]
        return cls(configs)
