# BR-27 Sensor Design

Provisional sensor suite in `src/mustika_sensors/config/br27_sensors.yaml` and `src/mustika_br_description/urdf/br27_sensors.xacro`:
- `br_imu` (`br_imu_link`, `100 Hz`)
- `br_front_rgb` (`br_camera_link` -> `br_camera_optical_frame`, `320x240`, `15 Hz`)
- `br_front_depth` (`br_depth_camera_link` -> `br_depth_optical_frame`, `320x240`, `15 Hz`)
- `br_lidar` (`br_lidar_link`, `360 samples`, `10 Hz`)
All mounting transforms and hardware specs (`U06` Livox Mid-360 / RealSense D435i) remain `PROVISIONAL`.
