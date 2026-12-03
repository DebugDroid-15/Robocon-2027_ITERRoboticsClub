# TR-27 Sensor Design

Provisional sensor suite in `src/mustika_sensors/config/tr27_sensors.yaml` and `src/mustika_tr_description/urdf/tr27_sensors.xacro`:
- `tr_imu` (`tr_imu_link`, `100 Hz`)
- `tr_front_rgb` (`tr_camera_link` -> `tr_camera_optical_frame`, `320x240 rgb8`, `15 Hz`) — **Live Gazebo + ROS 2 verified**
- `tr_front_depth` (`tr_depth_camera_link` -> `tr_depth_optical_frame`, `320x240 32FC1`, `15 Hz`) — **Live Gazebo + ROS 2 verified**
- `tr_lidar` (`tr_lidar_link`, `360 samples`, `10 Hz`)
All TR-27 sensor BOM and extrinsics (`U06`) remain `UNRESOLVED`.
