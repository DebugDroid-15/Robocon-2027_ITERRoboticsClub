# Localization & Sensor Fusion Architecture

- **Estimator (`mustika_sensors/localization.py`):** 6-state 2D SE(2) EKF (`[x_m, y_m, yaw_rad, vx_m_s, vy_m_s, wz_rad_s]`) with analytical Jacobian $F$, process noise $Q$, and Joseph-form covariance update.
- **Sensor Fusion (`mustika_sensors/sensor_fusion.py`):** Fuses wheel odometry (`[vx, vy, wz]`) and IMU yaw rate (`wz`), rejecting stale measurements (`> 0.25 s`).
- **Validation (`localization_validation_report.md`):** On a 2.0 s straight-line run (`vx=0.5 m/s`), `rmse_pos_m < 0.05 m`, `max_yaw_rad < 0.01 rad`, and stale measurements are rejected (`rejected_stale_count == 2`).
