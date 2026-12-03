"""Launch file for guided training exercise."""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, LogInfo
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    ex = LaunchConfiguration("exercise_id", default="ORI_001")
    return LaunchDescription([
        DeclareLaunchArgument("exercise_id", default_value="ORI_001"),
        LogInfo(msg=["Launching guided exercise: ", ex]),
    ])
