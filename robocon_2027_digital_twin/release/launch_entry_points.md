# Launch Entry Points

Because `colcon` is not installed, launch directly by file path from the workspace root after `source /opt/ros/jazzy/setup.bash`:
- `ros2 launch src/mustika_bringup/launch/system.launch.py mode:=arena`
- `ros2 launch src/mustika_bringup/launch/system.launch.py mode:=br_only`
- `ros2 launch src/mustika_bringup/launch/system.launch.py mode:=tr_only`
- `ros2 launch src/mustika_bringup/launch/system.launch.py mode:=dual_robot`
- `ros2 launch src/mustika_bringup/launch/system.launch.py mode:=practice_match`
- `ros2 launch src/mustika_control/launch/control_test.launch.py`
