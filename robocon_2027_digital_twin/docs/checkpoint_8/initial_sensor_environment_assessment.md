# Initial Sensor Environment Assessment — Checkpoint 8

**Date:** 2026-11-28  
**Runtime:** WSL2 `Ubuntu 24.04.4 LTS`, ROS 2 Jazzy, Gazebo Harmonic `8.11.0`, `ros_gz 1.0.22`, Python `3.12.3`.

## 1. Confirmed Gazebo Harmonic Sensor Plugins
- `gz-sim-imu-system` (`libgz-sim8-imu-system.so.8.11.0`)
- `gz-sim-sensors-system` (`libgz-sim8-sensors-system.so.8.11.0` — `camera`, `depth_camera`, `gpu_lidar`)
- `gz-sim-logical-camera-system` (`libgz-sim8-logical-camera-system.so.8.11.0`)

## 2. Confirmed ROS 2 & Python Libraries
- **ROS 2 Packages:** `robot_localization`, `cv_bridge`, `image_transport`, `pcl_conversions`, `ros_gz_bridge`, `ros_gz_image`, `sensor_msgs`, `tf2_sensor_msgs`.
- **Python Modules:** `numpy`, `scipy`, `cv2` (OpenCV), `PIL`.

## 3. Limitations & Decisions
- All sensor mounting poses, camera intrinsics, LiDAR angular resolutions, IMU noise parameters, and encoder resolutions are **`TIER 2 — PHYSICS-BASED SIMULATED SENSOR (PROVISIONAL)`** because physical hardware extrinsics and datasheets (`U06`) remain unresolved.
- **Localization:** Custom 2D EKF (`mustika_sensors/localization.py`) + `sensor_fusion.py` implemented in Python using wheel odometry + IMU yaw-rate/orientation, strictly isolated from Gazebo ground truth (ground truth is evaluation-only).
- **Perception:** Classical computer vision (`cv2` HSV colour + geometric contour segmentation) on the CP5 game-object colours (Earth brown, Sky blue, Mustika yellow/gold), explicitly classified as **Classical Computer Vision** (not ML).
