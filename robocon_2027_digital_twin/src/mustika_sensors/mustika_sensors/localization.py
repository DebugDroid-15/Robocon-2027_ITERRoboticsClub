"""2D SE(2) Extended Kalman Filter (EKF) for independent robot localization (NO ground truth input)."""

import math
import numpy as np
from numpy.typing import NDArray


def _wrap_angle(rad: float) -> float:
    return (rad + math.pi) % (2.0 * math.pi) - math.pi


class PlanarEKFLocalizer:
    """
    6-state 2D EKF: x = [x_m, y_m, yaw_rad, vx_m_s, vy_m_s, wz_rad_s]^T
    Prediction: constant-velocity body-frame kinematics rotated by yaw.
    Updates: wheel odometry body twist [vx, vy, wz] and IMU yaw-rate [wz].
    """

    def __init__(self, initial_state: NDArray[np.float64] | None = None) -> None:
        self.x = np.zeros(6, dtype=np.float64) if initial_state is None else np.asarray(initial_state, dtype=np.float64).copy()
        self.P = np.diag([0.05, 0.05, 0.02, 0.1, 0.1, 0.05]).astype(np.float64)
        self.Q = np.diag([1e-3, 1e-3, 5e-4, 2e-2, 2e-2, 1e-2]).astype(np.float64)
        self.last_stamp_s: float | None = None

    def predict(self, dt_s: float) -> None:
        if dt_s <= 0.0:
            raise ValueError(f"dt_s must be > 0, got {dt_s}")
        x, y, yaw, vx, vy, wz = self.x
        c, s = math.cos(yaw), math.sin(yaw)

        self.x[0] = x + (c * vx - s * vy) * dt_s
        self.x[1] = y + (s * vx + c * vy) * dt_s
        self.x[2] = _wrap_angle(yaw + wz * dt_s)

        F = np.eye(6, dtype=np.float64)
        F[0, 2] = (-s * vx - c * vy) * dt_s
        F[0, 3] = c * dt_s
        F[0, 4] = -s * dt_s
        F[1, 2] = (c * vx - s * vy) * dt_s
        F[1, 3] = s * dt_s
        F[1, 4] = c * dt_s
        F[2, 5] = dt_s

        self.P = F @ self.P @ F.T + self.Q * dt_s

    def update_wheel_odometry(self, vx_m_s: float, vy_m_s: float, wz_rad_s: float, R: NDArray[np.float64] | None = None) -> None:
        z = np.array([vx_m_s, vy_m_s, wz_rad_s], dtype=np.float64)
        if not np.all(np.isfinite(z)):
            raise ValueError("Non-finite wheel odometry measurement")
        H = np.zeros((3, 6), dtype=np.float64)
        H[0, 3] = 1.0
        H[1, 4] = 1.0
        H[2, 5] = 1.0
        R_mat = np.diag([0.02, 0.02, 0.02]) if R is None else R
        self._kalman_update(z, H, R_mat)

    def update_imu_yaw_rate(self, wz_rad_s: float, var_rad_s2: float = 0.002) -> None:
        if not math.isfinite(wz_rad_s):
            raise ValueError("Non-finite IMU yaw rate")
        z = np.array([wz_rad_s], dtype=np.float64)
        H = np.zeros((1, 6), dtype=np.float64)
        H[0, 5] = 1.0
        R_mat = np.array([[var_rad_s2]], dtype=np.float64)
        self._kalman_update(z, H, R_mat)

    def _kalman_update(self, z: NDArray[np.float64], H: NDArray[np.float64], R: NDArray[np.float64]) -> None:
        y = z - H @ self.x
        S = H @ self.P @ H.T + R
        K = self.P @ H.T @ np.linalg.inv(S)
        self.x = self.x + K @ y
        self.x[2] = _wrap_angle(float(self.x[2]))
        I_KH = np.eye(6, dtype=np.float64) - K @ H
        self.P = I_KH @ self.P @ I_KH.T + K @ R @ K.T
