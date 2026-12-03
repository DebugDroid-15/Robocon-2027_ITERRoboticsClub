"""Launch both BR-27 (/br) and TR-27 (/tr) independent control nodes."""

from pathlib import Path
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource


def generate_launch_description() -> LaunchDescription:
    ldir = Path(__file__).resolve().parent
    return LaunchDescription([
        IncludeLaunchDescription(PythonLaunchDescriptionSource(str(ldir / "br27_control.launch.py"))),
        IncludeLaunchDescription(PythonLaunchDescriptionSource(str(ldir / "tr27_control.launch.py"))),
    ])
