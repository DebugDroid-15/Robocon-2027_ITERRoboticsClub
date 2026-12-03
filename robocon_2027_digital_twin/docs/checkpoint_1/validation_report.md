# Validation Report — Checkpoint 1

| Check | Command | Exit Code | Result | Details |
|---|---|---|---|---|
| Environment Doctor | `./scripts/doctor.sh` | `1` | **EXPECTED FAIL (5 missing)** | Missing `colcon`, `rosdep`, `ros-jazzy-gz-ros2-control`, `python3-colcon-common-extensions`, `python3-rosdep` |
| Workspace Build | `./scripts/build.sh` | `2` | **BLOCKED** | Blocked by missing `colcon` (`python3-colcon-common-extensions`) |
| Source Integrity | `python3 scripts/verify_sources.py` | `0` | **PASS** | `verified=15, changed=0, missing=0` |
| JSON Schemas & Fixtures | `python3 scripts/validate_schemas.py` | `0` | **PASS** | 4 Draft 2020-12 schemas valid; 4 valid fixtures accepted; 4 invalid fixtures rejected; 12 `parameter_registry.yaml` entries valid |
| Python Unit Tests | `pytest` (via `./scripts/test.sh`) | `0` | **PASS** | `2 passed in 3.02s` (`test_provenance.py`, `test_workspace_metadata.py`) |
| Gazebo `/clock` Probe | `ros2 launch .../checkpoint_1_probe.launch.py` | `0` (probe) | **PASS** | `dart` physics (`0.001 s` step); `/clock` advanced from `1.249 s` to `4.040 s` |
