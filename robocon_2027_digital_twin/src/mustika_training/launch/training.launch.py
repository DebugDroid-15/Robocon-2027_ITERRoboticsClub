"""Launch file for MUSTIKA Training Platform."""

from launch import LaunchDescription
from launch.actions import LogInfo


def generate_launch_description():
    return LaunchDescription([LogInfo(msg="Launching mustika_training platform")])
