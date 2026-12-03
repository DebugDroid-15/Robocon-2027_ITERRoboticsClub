"""Launch safety supervisor node for a configurable robot namespace."""

from pathlib import Path
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess
from launch.substitutions import LaunchConfiguration


def generate_launch_description() -> LaunchDescription:
    pkg_dir = Path(__file__).resolve().parents[1]
    rid = DeclareLaunchArgument("robot_id", default_value="br")
    return LaunchDescription([
        rid,
        ExecuteProcess(
            cmd=["python3", "-c", f"import sys; sys.path.insert(0, '{pkg_dir}'); import rclpy; from mustika_control.ros_node import RobotControlNode; rclpy.init(); n=RobotControlNode('", LaunchConfiguration("robot_id"), "'); rclpy.spin(n)"],
            output="screen",
        ),
    ])
