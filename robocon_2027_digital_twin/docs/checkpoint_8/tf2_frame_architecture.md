# TF2 Frame Architecture

Both robots expose validated, non-conflicting sensor frames:
- `<r>_chassis_link` -> `<r>_imu_link`
- `<r>_chassis_link` -> `<r>_camera_link` -> `<r>_camera_optical_frame` (`rpy="-pi/2 0 -pi/2"`)
- `<r>_chassis_link` -> `<r>_depth_camera_link` -> `<r>_depth_optical_frame` (`rpy="-pi/2 0 -pi/2"`)
- `<r>_chassis_link` -> `<r>_lidar_link`
Verified in `test_sensor_configs_and_tf_frames_valid` via Xacro expansion.
