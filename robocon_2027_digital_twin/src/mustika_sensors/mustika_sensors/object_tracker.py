"""Nearest-neighbor temporal object tracker (Checkpoint 8)."""

from dataclasses import dataclass
import math
from .perception import ObjectDetection


@dataclass
class TrackedObject:
    track_id: int
    object_class: str
    position_m: tuple[float, float, float]
    last_seen_s: float
    confidence: float
    status: str = "ACTIVE"  # ACTIVE or LOST


class ObjectTracker:
    """Associates detections across frames using class + Euclidean distance gating."""

    def __init__(self, max_assoc_dist_m: float = 0.35, lost_timeout_s: float = 1.0) -> None:
        self.max_assoc_dist_m = max_assoc_dist_m
        self.lost_timeout_s = lost_timeout_s
        self._next_id = 1
        self.tracks: dict[int, TrackedObject] = {}

    def update(self, detections: list[ObjectDetection], now_s: float) -> list[TrackedObject]:
        matched_tracks: set[int] = set()
        for det in detections:
            if det.position_cam_m is None:
                continue
            best_tid = None
            best_dist = self.max_assoc_dist_m
            for tid, trk in self.tracks.items():
                if tid in matched_tracks or trk.object_class != det.object_class:
                    continue
                d = math.dist(trk.position_m, det.position_cam_m)
                if d <= best_dist:
                    best_dist = d
                    best_tid = tid
            if best_tid is not None:
                trk = self.tracks[best_tid]
                trk.position_m = det.position_cam_m
                trk.last_seen_s = now_s
                trk.confidence = det.confidence
                trk.status = "ACTIVE"
                matched_tracks.add(best_tid)
            else:
                tid = self._next_id
                self._next_id += 1
                self.tracks[tid] = TrackedObject(
                    track_id=tid,
                    object_class=det.object_class,
                    position_m=det.position_cam_m,
                    last_seen_s=now_s,
                    confidence=det.confidence,
                    status="ACTIVE",
                )
                matched_tracks.add(tid)

        for trk in self.tracks.values():
            if (now_s - trk.last_seen_s) > self.lost_timeout_s:
                trk.status = "LOST"
        return list(self.tracks.values())
