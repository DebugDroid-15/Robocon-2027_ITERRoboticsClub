"""Sensor fusion orchestrator with timestamp sync and stale-measurement rejection."""

from dataclasses import dataclass
import numpy as np
from .localization import PlanarEKFLocalizer


@dataclass
class FusedEstimate:
    stamp_s: float
    x_m: float
    y_m: float
    yaw_rad: float
    vx_m_s: float
    vy_m_s: float
    wz_rad_s: float
    covariance_diag: list[float]
    used_wheel_odom: bool
    used_imu: bool


class SensorFusionPipeline:
    """Fuses wheel odometry and IMU measurements into PlanarEKFLocalizer, rejecting stale data."""

    def __init__(self, max_staleness_s: float = 0.25) -> None:
        self.ekf = PlanarEKFLocalizer()
        self.max_staleness_s = max_staleness_s
        self.rejected_stale_count = 0

    def step(
        self,
        now_s: float,
        wheel_odom: tuple[float, float, float, float] | None = None,  # (stamp_s, vx, vy, wz)
        imu_wz: tuple[float, float] | None = None,  # (stamp_s, wz)
    ) -> FusedEstimate:
        if self.ekf.last_stamp_s is not None and now_s > self.ekf.last_stamp_s:
            self.ekf.predict(now_s - self.ekf.last_stamp_s)
        self.ekf.last_stamp_s = now_s

        used_odom = False
        if wheel_odom is not None:
            st, vx, vy, wz = wheel_odom
            if (now_s - st) <= self.max_staleness_s:
                self.ekf.update_wheel_odometry(vx, vy, wz)
                used_odom = True
            else:
                self.rejected_stale_count += 1

        used_imu = False
        if imu_wz is not None:
            st, wz = imu_wz
            if (now_s - st) <= self.max_staleness_s:
                self.ekf.update_imu_yaw_rate(wz)
                used_imu = True
            else:
                self.rejected_stale_count += 1

        return FusedEstimate(
            stamp_s=now_s,
            x_m=float(self.ekf.x[0]),
            y_m=float(self.ekf.x[1]),
            yaw_rad=float(self.ekf.x[2]),
            vx_m_s=float(self.ekf.x[3]),
            vy_m_s=float(self.ekf.x[4]),
            wz_rad_s=float(self.ekf.x[5]),
            covariance_diag=[float(v) for v in np.diag(self.ekf.P)],
            used_wheel_odom=used_odom,
            used_imu=used_imu,
        )
