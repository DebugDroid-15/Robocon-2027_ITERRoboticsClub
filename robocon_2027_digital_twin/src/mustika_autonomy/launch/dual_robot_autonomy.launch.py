"""Launch file for dual-robot BR-27 (/br/autonomy) and TR-27 (/tr/autonomy) stacks."""

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, LogInfo
from launch.launch_description_sources import PythonLaunchDescriptionSource
from pathlib import Path


def generate_launch_description():
    launch_dir = Path(__file__).resolve().parent
    return LaunchDescription([
        LogInfo(msg="Launching isolated dual-robot autonomy (/br/autonomy and /tr/autonomy)"),
        IncludeLaunchDescription(PythonLaunchDescriptionSource(str(launch_dir / "br27_autonomy.launch.py"))),
        IncludeLaunchDescription(PythonLaunchDescriptionSource(str(launch_dir / "tr27_autonomy.launch.py"))),
    ])
