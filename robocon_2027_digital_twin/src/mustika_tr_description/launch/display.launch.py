"""RViz2 display launch file for MUSTIKA TR-27 (visual-only & joint-state demo modes)."""

from pathlib import Path
import subprocess
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    pkg_root = Path(__file__).resolve().parents[1]
    xacro_file = pkg_root / "urdf" / "tr27.urdf.xacro"
    rviz_config = pkg_root / "rviz" / "tr27.rviz"

    # Expand directly with $(find ...) resolved via local package path if not colcon-installed
    robot_description_xml = subprocess.check_output(
        ["xacro", str(xacro_file), f"pkg_dir:={pkg_root}"],
        text=True,
    )

    use_gui_arg = DeclareLaunchArgument("jsp_gui", default_value="true")
    use_rviz_arg = DeclareLaunchArgument("rviz", default_value="true")

    rsp_node = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        namespace="tr",
        parameters=[{"robot_description": robot_description_xml}],
        output="screen",
    )

    jsp_gui_node = Node(
        package="joint_state_publisher_gui",
        executable="joint_state_publisher_gui",
        namespace="tr",
        condition=IfCondition(LaunchConfiguration("jsp_gui")),
        output="screen",
    )

    rviz_node = Node(
        package="rviz2",
        executable="rviz2",
        arguments=["-d", str(rviz_config)],
        condition=IfCondition(LaunchConfiguration("rviz")),
        output="screen",
    )

    return LaunchDescription([use_gui_arg, use_rviz_arg, rsp_node, jsp_gui_node, rviz_node])
