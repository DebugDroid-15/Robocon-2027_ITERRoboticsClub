# Object Perception & Tracking Report

- **Detector (`mustika_sensors/perception.py`):** `ClassicalObjectDetector` (**Classical Computer Vision**: `cv2` HSV colour thresholding + contour extraction + pinhole depth projection). Not ML.
- **Tracker (`mustika_sensors/object_tracker.py`):** `ObjectTracker` performs nearest-neighbor class-gated temporal association with persistent `track_id` and `LOST` status after `1.0 s`.
- **Validation (`perception_validation_report.md`):** Verified 100% precision/recall (`tp=3, fp=0, fn=0`) on synthetic BGR+depth scenes containing `earth_block`, `sky_block`, and `mustika_ball` at `1.5 m`, with persistent track IDs and `LOST` detection.
