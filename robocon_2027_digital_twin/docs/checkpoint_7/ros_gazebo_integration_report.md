# ROS–Gazebo Integration Report

Live `control_test.launch.py` execution in WSL2 verified:
- Initial `/tr/safety_state`: `DISARMED`
- `/tr/arm` (`std_srvs/srv/Trigger`): `success=True, message='armed'`
- `/tr/cmd_vel` (`TwistStamped`, `linear.x=0.5`) -> `/tr/odom` (`frame_id: tr/odom`, `child_frame_id: tr/base_link`, `x: -0.9125`, `stamp: 6.54s`)
- `/tr/estop` (`std_srvs/srv/Trigger`): `success=True, message='ESTOP_ACTIVE'`
- **Note:** Native Gazebo Harmonic systems + `ros_gz_bridge` used; `ros2_control` `controller_manager` remains blocked by missing `ros-jazzy-gz-ros2-control` and `colcon`.
