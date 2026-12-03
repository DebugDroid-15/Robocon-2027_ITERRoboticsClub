"""Minimal Gazebo Harmonic + ros_gz_bridge /clock probe launch file (Checkpoint 1)."""

from pathlib import Path
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    pkg_root = Path(__file__).resolve().parents[1]
    default_world = str(pkg_root / "worlds" / "checkpoint_1_probe.sdf")
    bridge_cfg = str(pkg_root / "config" / "bridge_clock.yaml")

    world_arg = DeclareLaunchArgument("world", default_value=default_world)

    gz_sim = ExecuteProcess(
        cmd=["gz", "sim", "-s", "-r", LaunchConfiguration("world")],
        output="screen",
    )

    clock_bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        name="clock_bridge",
        parameters=[{"config_file": bridge_cfg}],
        output="screen",
    )

    return LaunchDescription([world_arg, gz_sim, clock_bridge])
