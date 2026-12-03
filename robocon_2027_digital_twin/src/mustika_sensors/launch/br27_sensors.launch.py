"""Launch BR-27 sensor TF publisher (/br namespace)."""

from pathlib import Path
import subprocess
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    ws_root = Path(__file__).resolve().parents[3]
    br_pkg = ws_root / "src" / "mustika_br_description"
    urdf_xml = subprocess.check_output(
        ["xacro", str(br_pkg / "urdf" / "br27.urdf.xacro"), f"pkg_dir:={br_pkg}"],
        text=True,
    )
    return LaunchDescription([
        Node(
            package="robot_state_publisher",
            executable="robot_state_publisher",
            namespace="br",
            parameters=[{"robot_description": urdf_xml, "use_sim_time": True}],
            output="screen",
        )
    ])
