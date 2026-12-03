"""Launch file for live Gazebo Harmonic + ROS 2 autonomy mission test."""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, LogInfo
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from pathlib import Path


def generate_launch_description():
    scenario = LaunchConfiguration("scenario", default="waypoint_navigation")
    ctrl_launch = Path(__file__).resolve().parents[2] / "mustika_control" / "launch" / "control_test.launch.py"
    return LaunchDescription([
        DeclareLaunchArgument("scenario", default_value="waypoint_navigation"),
        LogInfo(msg=["Launching CP9 live mission test for scenario: ", scenario]),
        IncludeLaunchDescription(PythonLaunchDescriptionSource(str(ctrl_launch))),
    ])
