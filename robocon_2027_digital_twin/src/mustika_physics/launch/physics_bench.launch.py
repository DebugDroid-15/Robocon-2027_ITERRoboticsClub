"""Launch a single isolated Checkpoint 6 physics bench world with /clock bridge."""

from pathlib import Path
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess
from launch.conditions import IfCondition, UnlessCondition
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    pkg_root = Path(__file__).resolve().parents[1]
    ws_root = pkg_root.parents[1]
    bridge_cfg = str(ws_root / "src" / "mustika_bringup" / "config" / "bridge_clock.yaml")

    world_name_arg = DeclareLaunchArgument("world_file", default_value="br_omni_contact_bench.sdf")
    gui_arg = DeclareLaunchArgument("gui", default_value="false")

    world_path = PathJoinSubstitution([str(pkg_root / "worlds"), LaunchConfiguration("world_file")])

    gz_headless = ExecuteProcess(
        cmd=["gz", "sim", "-s", "-r", world_path],
        condition=UnlessCondition(LaunchConfiguration("gui")),
        output="screen",
    )
    gz_gui = ExecuteProcess(
        cmd=["gz", "sim", "-r", world_path],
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
    return LaunchDescription([world_name_arg, gui_arg, gz_headless, gz_gui, clock_bridge])
