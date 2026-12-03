"""Classical computer vision object perception for Earth, Sky, and Mustika (cv2 HSV + contour)."""

from dataclasses import dataclass
import math
import cv2
import numpy as np
from numpy.typing import NDArray


@dataclass(frozen=True)
class ObjectDetection:
    object_class: str
    confidence: float
    bbox_xywh: tuple[int, int, int, int]
    centroid_px: tuple[float, float]
    position_cam_m: tuple[float, float, float] | None
    frame_id: str
    timestamp_s: float
    method: str = "classical_cv_hsv_contour"


# HSV ranges tuned to CP5 SDF materials:
# earth_block (brown), sky_block (blue), mustika_ball (yellow/gold)
DEFAULT_HSV_THRESHOLDS: dict[str, tuple[tuple[int, int, int], tuple[int, int, int]]] = {
    "earth_block": ((8, 60, 40), (24, 255, 200)),
    "sky_block": ((95, 70, 60), (130, 255, 255)),
    "mustika_ball": ((20, 100, 120), (35, 255, 255)),
}


class ClassicalObjectDetector:
    """Rule-based / classical CV detector for ROBOCON 2027 game objects."""

    def __init__(self, hfov_rad: float = 1.04719755, min_area_px: int = 40) -> None:
        self.hfov_rad = hfov_rad
        self.min_area_px = min_area_px

    def detect(
        self,
        bgr_image: NDArray[np.uint8],
        depth_image_m: NDArray[np.float32] | None = None,
        frame_id: str = "camera_optical_frame",
        timestamp_s: float = 0.0,
    ) -> list[ObjectDetection]:
        h, w = bgr_image.shape[:2]
        fx = (w / 2.0) / math.tan(self.hfov_rad / 2.0)
        fy = fx
        cx, cy = w / 2.0, h / 2.0

        hsv = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2HSV)
        detections: list[ObjectDetection] = []

        for cls_name, (lo, hi) in DEFAULT_HSV_THRESHOLDS.items():
            mask = cv2.inRange(hsv, np.array(lo, dtype=np.uint8), np.array(hi, dtype=np.uint8))
            contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            for cnt in contours:
                area = float(cv2.contourArea(cnt))
                if area < self.min_area_px:
                    continue
                x, y, bw, bh = cv2.boundingRect(cnt)
                uc = x + bw / 2.0
                vc = y + bh / 2.0
                pos_cam = None
                if depth_image_m is not None:
                    z_m = float(depth_image_m[min(int(vc), h - 1), min(int(uc), w - 1)])
                    if math.isfinite(z_m) and z_m > 0.05:
                        x_cam = ((uc - cx) / fx) * z_m
                        y_cam = ((vc - cy) / fy) * z_m
                        pos_cam = (x_cam, y_cam, z_m)
                conf = min(1.0, area / (w * h * 0.1))
                detections.append(
                    ObjectDetection(
                        object_class=cls_name,
                        confidence=round(conf, 3),
                        bbox_xywh=(int(x), int(y), int(bw), int(bh)),
                        centroid_px=(uc, vc),
                        position_cam_m=pos_cam,
                        frame_id=frame_id,
                        timestamp_s=timestamp_s,
                    )
                )
        return detections
