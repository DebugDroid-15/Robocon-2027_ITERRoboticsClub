# Known Sensor Limitations — Checkpoint 8

1. Physical sensor BOM, extrinsics, encoder PPR, IMU noise, and camera calibration (`U06`) are unresolved; all profiles are provisional.
2. In the 16 s live `tr27_sensors.launch.py` probe, RGB `image_raw` (`320x240 rgb8`), `camera_info`, and Depth `image_raw` (`320x240 32FC1`) published live; `/tr/imu/data` and `/tr/lidar/scan` timed out within that single-window probe and require a dedicated longer-timeout check.
3. Classical CV HSV detector assumes documented CP5 colours under uniform lighting.
