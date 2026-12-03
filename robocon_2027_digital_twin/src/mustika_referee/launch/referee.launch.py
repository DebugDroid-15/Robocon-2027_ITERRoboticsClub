"""Launch file for standalone MUSTIKA referee node."""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, LogInfo
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    ruleset = LaunchConfiguration("ruleset", default="provisional_test_v1")
    return LaunchDescription([
        DeclareLaunchArgument("ruleset", default_value="provisional_test_v1"),
        LogInfo(msg=["Launching mustika_referee with ruleset: ", ruleset]),
    ])
