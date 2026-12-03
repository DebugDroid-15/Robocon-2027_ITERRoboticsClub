"""Configurable 4-wheel omni-drive kinematics (Jacobian formulation, SI units)."""

from dataclasses import dataclass
import math
import numpy as np
from numpy.typing import ArrayLike, NDArray
from ..mathematics.matrices import pseudoinverse, condition_number
from ..mathematics.vectors import normalize
from ..units import require_positive, require_finite


@dataclass(frozen=True)
class OmniWheelConfig:
    """Configuration for a single omni wheel in the robot base frame (REP-103: X fwd, Y left, Z up)."""

    name: str
    position_xy_m: tuple[float, float]
    rolling_direction_xy: tuple[float, float]
    wheel_radius_m: float
    drive_sign: float = 1.0

    def __post_init__(self) -> None:
        require_positive(self.wheel_radius_m, f"{self.name}.wheel_radius_m")
        if self.drive_sign not in (-1.0, 1.0):
            raise ValueError(f"{self.name}.drive_sign must be +1.0 or -1.0")
        normalize([self.rolling_direction_xy[0], self.rolling_direction_xy[1]])


class OmniDriveKinematics:
    """
    Configurable 4-wheel omni-drive kinematics.
    Wheel equation: t_i^T (v + w_z k_hat x r_i) = drive_sign_i * R_i * omega_i
    where k_hat x r_i = (-y_i, x_i).
    """

    def __init__(self, wheels: list[OmniWheelConfig]) -> None:
        if len(wheels) != 4:
            raise ValueError(f"Expected 4 wheels, got {len(wheels)}")
        self.wheels = wheels
        rows = []
        for w in wheels:
            tx, ty = normalize([w.rolling_direction_xy[0], w.rolling_direction_xy[1]])
            rx, ry = require_finite(w.position_xy_m[0], "rx"), require_finite(w.position_xy_m[1], "ry")
            denom = w.drive_sign * w.wheel_radius_m
            rows.append([tx / denom, ty / denom, (ty * rx - tx * ry) / denom])
        self._j = np.array(rows, dtype=np.float64)
        # Validate rank=3 (raises SingularConfigurationError if degenerate)
        self._j_pinv = pseudoinverse(self._j, min_rank=3)

    @property
    def jacobian(self) -> NDArray[np.float64]:
        """Return 4x3 inverse-kinematics Jacobian (omega_rad_s = J @ [vx, vy, wz])."""
        return self._j.copy()

    @property
    def condition_number(self) -> float:
        return condition_number(self._j)

    def inverse_kinematics(self, vx_m_s: float, vy_m_s: float, wz_rad_s: float) -> NDArray[np.float64]:
        """Compute wheel angular velocities [rad/s] from body twist (vx, vy, wz)."""
        xi = np.array([
            require_finite(vx_m_s, "vx_m_s"),
            require_finite(vy_m_s, "vy_m_s"),
            require_finite(wz_rad_s, "wz_rad_s"),
        ], dtype=np.float64)
        return self._j @ xi

    def wheel_linear_velocities(self, wheel_omega_rad_s: ArrayLike) -> NDArray[np.float64]:
        """Convert wheel angular velocities [rad/s] to tangential linear speeds [m/s]."""
        w_arr = np.asarray(wheel_omega_rad_s, dtype=np.float64)
        if w_arr.shape != (4,):
            raise ValueError(f"Expected 4 wheel speeds, got {w_arr.shape}")
        radii = np.array([w.wheel_radius_m for w in self.wheels], dtype=np.float64)
        return w_arr * radii

    def forward_kinematics(self, wheel_omega_rad_s: ArrayLike) -> tuple[float, float, float]:
        """Reconstruct body twist (vx [m/s], vy [m/s], wz [rad/s]) via pseudoinverse."""
        w_arr = np.asarray(wheel_omega_rad_s, dtype=np.float64)
        if w_arr.shape != (4,) or not np.all(np.isfinite(w_arr)):
            raise ValueError("Expected finite 4-vector of wheel angular velocities [rad/s]")
        xi = self._j_pinv @ w_arr
        return (float(xi[0]), float(xi[1]), float(xi[2]))

    @classmethod
    def synthetic_symmetric_diagonal(
        cls,
        layout_radius_m: float,
        wheel_radius_m: float,
    ) -> "OmniDriveKinematics":
        """
        Create a synthetic 45-deg X-omni configuration (FL, FR, RL, RR) for unit testing.
        NOT verified BR-27 CAD geometry.
        """
        r_lay = require_positive(layout_radius_m, "layout_radius_m")
        d = r_lay / math.sqrt(2.0)
        s = 1.0 / math.sqrt(2.0)
        # CCW tangential directions around +Z: (-y, x) normalized
        configs = [
            OmniWheelConfig("FL", (+d, +d), (-s, +s), wheel_radius_m, drive_sign=1.0),
            OmniWheelConfig("FR", (+d, -d), (+s, +s), wheel_radius_m, drive_sign=1.0),
            OmniWheelConfig("RL", (-d, +d), (-s, -s), wheel_radius_m, drive_sign=1.0),
            OmniWheelConfig("RR", (-d, -d), (+s, -s), wheel_radius_m, drive_sign=1.0),
        ]
        return cls(configs)
