"""Launch file for dual-robot BR-27 + TR-27 match."""

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, LogInfo
from launch.launch_description_sources import PythonLaunchDescriptionSource
from pathlib import Path


def generate_launch_description():
    launch_dir = Path(__file__).resolve().parent
    return LaunchDescription([
        LogInfo(msg="Launching dual-robot match (/br and /tr isolated)"),
        IncludeLaunchDescription(PythonLaunchDescriptionSource(str(launch_dir / "referee.launch.py"))),
    ])
