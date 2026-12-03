"""Combined launch: ROBOCON 2027 Provisional Arena + BR-27 (/br) + TR-27 (/tr)."""

from pathlib import Path
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration


def generate_launch_description() -> LaunchDescription:
    launch_dir = Path(__file__).resolve().parent
    gui_arg = DeclareLaunchArgument("gui", default_value="false")

    arena = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(str(launch_dir / "arena.launch.py")),
        launch_arguments={"gui": LaunchConfiguration("gui")}.items(),
    )
    br = IncludeLaunchDescription(PythonLaunchDescriptionSource(str(launch_dir / "spawn_br27.launch.py")))
    tr = IncludeLaunchDescription(PythonLaunchDescriptionSource(str(launch_dir / "spawn_tr27.launch.py")))

    return LaunchDescription([gui_arg, arena, br, tr])
