"""Launch file for MUSTIKA BR-27 autonomous navigation & manipulation stack."""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, LogInfo
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    mission = LaunchConfiguration("mission", default="waypoint_navigation")
    return LaunchDescription([
        DeclareLaunchArgument("mission", default_value="waypoint_navigation"),
        DeclareLaunchArgument("namespace", default_value="/br/autonomy"),
        LogInfo(msg=["Launching BR-27 autonomy stack in /br/autonomy for mission: ", mission]),
    ])
