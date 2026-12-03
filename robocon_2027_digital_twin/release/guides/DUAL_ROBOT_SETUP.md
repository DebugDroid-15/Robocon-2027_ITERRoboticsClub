# Dual-Robot Setup

Launch both BR-27 (`/br`) and TR-27 (`/tr`) in one shared Gazebo Harmonic arena:
```bash
source /opt/ros/jazzy/setup.bash
ros2 launch src/mustika_bringup/launch/system.launch.py mode:=dual_robot
```
