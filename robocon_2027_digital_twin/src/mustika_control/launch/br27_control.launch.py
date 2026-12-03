"""Launch BR-27 independent control & safety node (/br namespace, starts DISARMED)."""

from pathlib import Path
from launch import LaunchDescription
from launch.actions import ExecuteProcess


def generate_launch_description() -> LaunchDescription:
    pkg_dir = Path(__file__).resolve().parents[1]
    return LaunchDescription([
        ExecuteProcess(
            cmd=["python3", "-c", f"import sys; sys.path.insert(0, '{pkg_dir}'); import rclpy; from mustika_control.ros_node import RobotControlNode; rclpy.init(); n=RobotControlNode('br'); rclpy.spin(n)"],
            output="screen",
        )
    ])
