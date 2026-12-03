"""Launch Gazebo sensor test world + ros_gz_bridge for IMU, RGB, Depth, and LiDAR."""

from pathlib import Path
from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    pkg_dir = Path(__file__).resolve().parents[1]
    world_path = str(pkg_dir / "worlds" / "sensor_test_world.sdf")

    gz = ExecuteProcess(cmd=["gz", "sim", "-s", "-r", world_path], output="screen")
    bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        name="sensor_bridge",
        arguments=[
            "/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock",
            "/tr/imu/data@sensor_msgs/msg/Imu[gz.msgs.IMU",
            "/tr/camera/front/image_raw@sensor_msgs/msg/Image[gz.msgs.Image",
            "/tr/camera/front/camera_info@sensor_msgs/msg/CameraInfo[gz.msgs.CameraInfo",
            "/tr/depth/image_raw@sensor_msgs/msg/Image[gz.msgs.Image",
            "/tr/lidar/scan@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan",
        ],
        output="screen",
    )
    return LaunchDescription([gz, bridge])
