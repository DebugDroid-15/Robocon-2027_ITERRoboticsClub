"""Launch ROBOCON 2027 Provisional Arena in Gazebo Harmonic with single /clock bridge."""

import os
from pathlib import Path
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess, SetEnvironmentVariable
from launch.conditions import IfCondition, UnlessCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    pkg_root = Path(__file__).resolve().parents[1]
    ws_root = pkg_root.parents[1]
    models_path = f"{pkg_root / 'models'}:{pkg_root / 'models' / 'game_objects'}"
    existing = os.environ.get("GZ_SIM_RESOURCE_PATH", "")
    full_res = f"{models_path}:{existing}" if existing else models_path

    world_default = str(pkg_root / "worlds" / "robocon_2027_provisional.sdf")
    bridge_cfg = str(ws_root / "src" / "mustika_bringup" / "config" / "bridge_clock.yaml")

    gui_arg = DeclareLaunchArgument("gui", default_value="false")
    world_arg = DeclareLaunchArgument("world", default_value=world_default)

    set_res = SetEnvironmentVariable("GZ_SIM_RESOURCE_PATH", full_res)

    gz_headless = ExecuteProcess(
        cmd=["gz", "sim", "-s", "-r", LaunchConfiguration("world")],
        condition=UnlessCondition(LaunchConfiguration("gui")),
        output="screen",
    )
    gz_gui = ExecuteProcess(
        cmd=["gz", "sim", "-r", LaunchConfiguration("world")],
        condition=IfCondition(LaunchConfiguration("gui")),
        output="screen",
    )

    clock_bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        name="clock_bridge",
        parameters=[{"config_file": bridge_cfg}],
        output="screen",
    )

    return LaunchDescription([gui_arg, world_arg, set_res, gz_headless, gz_gui, clock_bridge])
