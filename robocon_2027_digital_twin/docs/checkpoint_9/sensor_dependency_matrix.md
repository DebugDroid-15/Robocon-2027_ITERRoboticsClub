# Checkpoint 9 — Sensor Dependency Matrix

| Autonomy Capability | Primary Sensor / CP8 Source | Degraded / Fallback Behaviour | Ground Truth Used? |
|---|---|---|---|
| Global & Local Pose | CP8 `SensorFusionPipeline` (`/tr/odom`, `/br/odom`, IMU) | `SensorHealthMonitor` `STALE`/`LOST` triggers `SAFETY_ABORTED` | **No** (`ground_truth_used = False`) |
| Obstacle Costmap | CP8 LiDAR / Depth obstacle points | Static arena boundaries + last valid inflated costmap; blocked path triggers bounded `RecoveryManager` | **No** |
| Object Approach | CP8 `ObjectDetection` (`position_cam_m`, `timestamp_s`) | `STALE` (>0.5 s) or `INVALID_DEPTH` (NaN/None) rejects target -> `OBJECT_LOST` | **No** |
| Live Gazebo Probe Notes | CP8 verified live RGB `camera_info`/`image_raw` & Depth `image_raw` on `/tr/*`; `/tr/imu/data` & `/tr/lidar/scan` timed out in 16 s CP8 probe | Autonomy mission tests use odometry/sensor-health supervision and deterministic CP8 `ObjectDetection` inputs | **No** |
