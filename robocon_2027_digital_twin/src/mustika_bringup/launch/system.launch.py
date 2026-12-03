"""Unified system bringup entry point for MUSTIKA ROBOCON 2027 (Checkpoint 12)."""

from pathlib import Path
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, LogInfo
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PythonExpression


def generate_launch_description() -> LaunchDescription:
    src_root = Path(__file__).resolve().parents[2]
    mode = LaunchConfiguration("mode", default="arena")
    gui = LaunchConfiguration("gui", default="false")

    arena_launch = str(src_root / "mustika_arena" / "launch" / "arena.launch.py")
    br_spawn = str(src_root / "mustika_arena" / "launch" / "spawn_br27.launch.py")
    tr_spawn = str(src_root / "mustika_arena" / "launch" / "spawn_tr27.launch.py")
    dual_launch = str(src_root / "mustika_arena" / "launch" / "dual_robot_arena.launch.py")
    referee_launch = str(src_root / "mustika_referee" / "launch" / "referee.launch.py")
    training_launch = str(src_root / "mustika_training" / "launch" / "training.launch.py")

    return LaunchDescription([
        DeclareLaunchArgument("mode", default_value="arena", description="arena | br_only | tr_only | dual_robot | practice_match"),
        DeclareLaunchArgument("gui", default_value="false", description="Launch Gazebo GUI (false = headless)"),
        LogInfo(msg=["MUSTIKA ROBOCON 2027 unified bringup starting in mode=", mode, " gui=", gui]),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(arena_launch),
            condition=IfCondition(PythonExpression(["'", mode, "' in ['arena', 'br_only', 'tr_only']"])),
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(br_spawn),
            condition=IfCondition(PythonExpression(["'", mode, "' == 'br_only'"])),
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(tr_spawn),
            condition=IfCondition(PythonExpression(["'", mode, "' == 'tr_only'"])),
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(dual_launch),
            condition=IfCondition(PythonExpression(["'", mode, "' in ['dual_robot', 'practice_match']"])),
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(referee_launch),
            condition=IfCondition(PythonExpression(["'", mode, "' == 'practice_match'"])),
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(training_launch),
            condition=IfCondition(PythonExpression(["'", mode, "' == 'practice_match'"])),
        ),
    ])
