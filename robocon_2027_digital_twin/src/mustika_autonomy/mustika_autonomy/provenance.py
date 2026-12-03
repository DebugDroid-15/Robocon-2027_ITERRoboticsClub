"""Autonomy provenance tracker verifying zero ground-truth leakage into operational inputs."""

from dataclasses import dataclass, field


@dataclass
class AutonomyProvenance:
    robot_id: str
    namespace: str
    localization_source: str = "cp8_sensor_fusion_odom_imu"
    perception_source: str = "cp8_camera_depth_perception"
    obstacle_source: str = "cp8_lidar_depth_costmap"
    ground_truth_used: bool = False
    events: list[str] = field(default_factory=list)

    def assert_no_ground_truth(self) -> None:
        if self.ground_truth_used:
            raise RuntimeError("Operational autonomy violated ground-truth isolation rule")

    def log_event(self, message: str) -> None:
        self.events.append(message)
