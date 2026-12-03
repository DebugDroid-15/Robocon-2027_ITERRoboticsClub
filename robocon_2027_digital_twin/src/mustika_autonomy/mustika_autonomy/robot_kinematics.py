"""Independent BR-27 and TR-27 kinematic adapters wrapping mustika_engineering."""

import math
from pathlib import Path
import sys
import numpy as np

_ENG_DIR = Path(__file__).resolve().parents[2] / "mustika_engineering"
if str(_ENG_DIR) not in sys.path:
    sys.path.insert(0, str(_ENG_DIR))

from mustika_engineering.kinematics import MecanumDriveKinematics, OmniDriveKinematics


class BaseRobotKinematicsAdapter:
    """Shared interface for BR-27 (omni) and TR-27 (mecanum) kinematic adapters."""

    def __init__(
        self,
        robot_id: str,
        max_wheel_rad_s: float = 25.0,
        max_vx_m_s: float = 1.0,
        max_wz_rad_s: float = 2.0,
        footprint_radius_m: float = 0.35,
        inflation_radius_m: float = 0.45,
    ) -> None:
        self.robot_id = robot_id
        self.max_wheel_rad_s = max_wheel_rad_s
        self.max_vx_m_s = max_vx_m_s
        self.max_wz_rad_s = max_wz_rad_s
        self.footprint_radius_m = footprint_radius_m
        self.inflation_radius_m = inflation_radius_m

    def body_to_wheel_velocities(self, vx_m_s: float, vy_m_s: float, wz_rad_s: float) -> list[float]:
        raise NotImplementedError

    def wheel_to_body_velocity(self, wheel_omega_rad_s: list[float]) -> tuple[float, float, float]:
        raise NotImplementedError

    def validate_command(self, vx_m_s: float, vy_m_s: float, wz_rad_s: float) -> bool:
        return all(math.isfinite(v) for v in (vx_m_s, vy_m_s, wz_rad_s))

    def limit_velocity(self, vx_m_s: float, vy_m_s: float, wz_rad_s: float) -> tuple[float, float, float]:
        w = self.body_to_wheel_velocities(vx_m_s, vy_m_s, wz_rad_s)
        max_w = max(abs(val) for val in w)
        if max_w > self.max_wheel_rad_s and max_w > 1e-9:
            scale = self.max_wheel_rad_s / max_w
            return (vx_m_s * scale, vy_m_s * scale, wz_rad_s * scale)
        return (vx_m_s, vy_m_s, wz_rad_s)

    def estimate_motion_capability(self) -> dict[str, object]:
        raise NotImplementedError


class BR27KinematicsAdapter(BaseRobotKinematicsAdapter):
    """BR-27 4-wheel diagonal omni adapter (preserves U02 wheel-axis discrepancy as provisional)."""

    def __init__(self, wheel_axis_mode: str = "shaft_bore_candidate") -> None:
        super().__init__("br", max_wheel_rad_s=25.0)
        self.wheel_axis_mode = wheel_axis_mode
        self._omni = OmniDriveKinematics.synthetic_symmetric_diagonal(layout_radius_m=0.280, wheel_radius_m=0.0381)

    def body_to_wheel_velocities(self, vx_m_s: float, vy_m_s: float, wz_rad_s: float) -> list[float]:
        return [float(v) for v in self._omni.inverse_kinematics(vx_m_s, vy_m_s, wz_rad_s)]

    def wheel_to_body_velocity(self, wheel_omega_rad_s: list[float]) -> tuple[float, float, float]:
        return self._omni.forward_kinematics(wheel_omega_rad_s)

    def estimate_motion_capability(self) -> dict[str, object]:
        return {
            "robot_id": "br",
            "drive_type": "diagonal_omni",
            "wheel_axis_mode": self.wheel_axis_mode,
            "status": "PROVISIONAL (U02 wheel-axis discrepancy unresolved)",
        }


class TR27KinematicsAdapter(BaseRobotKinematicsAdapter):
    """TR-27 4-wheel mecanum adapter (preserves CP6 DART anisotropic-friction limitation)."""

    def __init__(self) -> None:
        super().__init__("tr", max_wheel_rad_s=20.0)
        self._mec = MecanumDriveKinematics.from_dimensions(wheelbase_m=0.354, track_width_m=0.600, wheel_radius_m=0.076)

    def body_to_wheel_velocities(self, vx_m_s: float, vy_m_s: float, wz_rad_s: float) -> list[float]:
        return [float(v) for v in self._mec.inverse_kinematics(vx_m_s, vy_m_s, wz_rad_s)]

    def wheel_to_body_velocity(self, wheel_omega_rad_s: list[float]) -> tuple[float, float, float]:
        return self._mec.forward_kinematics(wheel_omega_rad_s)

    def estimate_motion_capability(self) -> dict[str, object]:
        return {
            "robot_id": "tr",
            "drive_type": "mecanum_ab",
            "status": "PROVISIONAL (DART isotropic friction limitation)",
        }
