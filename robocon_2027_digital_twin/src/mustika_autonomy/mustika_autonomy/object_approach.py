"""Sensor-derived object approach planner integrating CP8 perception outputs."""

from dataclasses import dataclass
import math
from pathlib import Path
import sys

_SENS_DIR = Path(__file__).resolve().parents[2] / "mustika_sensors"
if str(_SENS_DIR) not in sys.path:
    sys.path.insert(0, str(_SENS_DIR))

from mustika_sensors.perception import ObjectDetection


@dataclass(frozen=True)
class ApproachTarget:
    object_class: str
    estimated_pose_robot_m: tuple[float, float, float]
    standoff_pose_robot_m: tuple[float, float, float]
    status: str  # VALID, STALE, INVALID_DEPTH


class ObjectApproachPlanner:
    """Computes standoff approach targets from CP8 camera/depth detections (never ground truth)."""

    def __init__(self, max_detection_age_s: float = 0.5, standoff_distance_m: float = 0.45) -> None:
        self.max_detection_age_s = max_detection_age_s
        self.standoff_distance_m = standoff_distance_m

    def compute_approach(self, det: ObjectDetection, now_s: float) -> ApproachTarget:
        if (now_s - det.timestamp_s) > self.max_detection_age_s:
            return ApproachTarget(det.object_class, (0.0, 0.0, 0.0), (0.0, 0.0, 0.0), "STALE")
        if det.position_cam_m is None or not all(math.isfinite(v) for v in det.position_cam_m):
            return ApproachTarget(det.object_class, (0.0, 0.0, 0.0), (0.0, 0.0, 0.0), "INVALID_DEPTH")

        # Optical frame (+Z forward, +X right, +Y down) -> robot base approx (+X forward, +Y left)
        cx, cy, cz = det.position_cam_m
        rx, ry, rz = cz, -cx, -cy
        dist = math.hypot(rx, ry)
        scale = max(0.0, dist - self.standoff_distance_m) / max(dist, 1e-6)
        return ApproachTarget(
            object_class=det.object_class,
            estimated_pose_robot_m=(rx, ry, rz),
            standoff_pose_robot_m=(rx * scale, ry * scale, 0.0),
            status="VALID",
        )
