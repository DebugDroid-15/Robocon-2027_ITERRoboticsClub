# Checkpoint 11 — Resource Assessment

Designed for 16 GB RAM and RTX 2050 4 GB GPU:
- Headless Python/pytest execution runs in a single process with SQLite3 (`:memory:` or local file), zero ML model downloads, and zero simultaneous Gazebo instances.
- GPU acceleration is not claimed (`gpu_acceleration_claimed: false`).
