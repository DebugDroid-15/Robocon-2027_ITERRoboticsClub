"""Launch file for full competition match (arena + referee)."""

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, LogInfo
from launch.launch_description_sources import PythonLaunchDescriptionSource
from pathlib import Path


def generate_launch_description():
    launch_dir = Path(__file__).resolve().parent
    return LaunchDescription([
        LogInfo(msg="Launching MUSTIKA ROBOCON 2027 provisional match"),
        IncludeLaunchDescription(PythonLaunchDescriptionSource(str(launch_dir / "referee.launch.py"))),
    ])
