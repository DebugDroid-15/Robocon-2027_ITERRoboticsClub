"""Spawn MUSTIKA TR-27 robot_state_publisher & Gazebo entity under /tr namespace."""

from pathlib import Path
import subprocess
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    ws_root = Path(__file__).resolve().parents[3]
    tr_pkg = ws_root / "src" / "mustika_tr_description"
    urdf_xml = subprocess.check_output(
        ["xacro", str(tr_pkg / "urdf" / "tr27.urdf.xacro"), f"pkg_dir:={tr_pkg}"],
        text=True,
    )

    x_arg = DeclareLaunchArgument("x", default_value="-4.5")
    y_arg = DeclareLaunchArgument("y", default_value="2.0")
    z_arg = DeclareLaunchArgument("z", default_value="0.01")

    rsp = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        namespace="tr",
        parameters=[{"robot_description": urdf_xml, "use_sim_time": True, "frame_prefix": ""}],
        output="screen",
    )

    spawn = Node(
        package="ros_gz_sim",
        executable="create",
        namespace="tr",
        arguments=[
            "-name", "mustika_tr27",
            "-topic", "/tr/robot_description",
            "-x", LaunchConfiguration("x"),
            "-y", LaunchConfiguration("y"),
            "-z", LaunchConfiguration("z"),
        ],
        output="screen",
    )

    return LaunchDescription([x_arg, y_arg, z_arg, rsp, spawn])
