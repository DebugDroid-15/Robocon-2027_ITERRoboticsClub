# Sensor Architecture & Design (BR-27 & TR-27)

- **Package:** `src/mustika_sensors/`
- **Configs (`config/`):** `br27_sensors.yaml`, `tr27_sensors.yaml`, `imu_profiles.yaml`, `camera_profiles.yaml`, `depth_profiles.yaml`, `lidar_profiles.yaml`, `encoder_profiles.yaml`, `sensor_noise.yaml`, `localization.yaml`, `perception.yaml`, `sensor_provenance.yaml`.
- **Fidelity Tiers:** IMU, RGB, Depth, and LiDAR are `TIER_2_PHYSICS_SIMULATED` (provisional mounting & parameters, `U06` unresolved); Simulated Encoder is `TIER_1_SYNTHETIC_SENSOR`.
- **TF2 Frames:** Both `br27_sensors.xacro` and `tr27_sensors.xacro` attach `imu_link`, `camera_link -> camera_optical_frame`, `depth_camera_link -> depth_optical_frame`, and `lidar_link` to `<r>_chassis_link` with REP-103 optical rotations `(-pi/2, 0, -pi/2)`.
