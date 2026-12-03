"""Launch file for competition practice session."""

from launch import LaunchDescription
from launch.actions import LogInfo


def generate_launch_description():
    return LaunchDescription([LogInfo(msg="Launching competition practice session (provisional_test_v1)")])
