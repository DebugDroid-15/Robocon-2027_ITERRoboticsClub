"""Launch Gazebo control test world + ros_gz_bridge + TR-27 control node."""

from pathlib import Path
from launch import LaunchDescription
from launch.actions import ExecuteProcess, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    pkg_dir = Path(__file__).resolve().parents[1]
    world_path = str(pkg_dir / "worlds" / "control_test_world.sdf")

    gz = ExecuteProcess(cmd=["gz", "sim", "-s", "-r", world_path], output="screen")
    bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        name="control_test_bridge",
        arguments=[
            "/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock",
            "/tr/gz/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist",
            "/tr/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry",
            "/tr/joint_states@sensor_msgs/msg/JointState[gz.msgs.Model",
        ],
        output="screen",
    )
    tr_ctrl = IncludeLaunchDescription(PythonLaunchDescriptionSource(str(pkg_dir / "launch" / "tr27_control.launch.py")))
    return LaunchDescription([gz, bridge, tr_ctrl])
