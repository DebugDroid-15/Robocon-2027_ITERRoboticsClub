# Checkpoint 9 — Test Results

## 1. Full Workspace Verification (`./scripts/test.sh`)
Run in WSL2 Ubuntu 24.04:
1. **Source Integrity Verification (`verify_sources.py`):** `verified=15, changed=0, missing=0` (original `Robocon/` untouched).
2. **JSON Schema Validation:** All 4 schemas (`common.schema.json`, `parameter.schema.json`, `scenario.schema.json`, `batch_result.schema.json`), valid/invalid fixtures, and all 12 `parameter_registry.yaml` entries validated.
3. **Python Unit & Integration Tests (`pytest`):** **49 passed in 20.29s** (0 failed, 0 skipped):
   - `mustika_engineering`: 15 passed
   - `mustika_physics`: 3 passed
   - `mustika_control`: 5 passed
   - `mustika_sensors`: 5 passed
   - `mustika_autonomy`: 12 passed
   - `tests/unit`: 9 passed (including `test_workspace_metadata.py` asserting all 11 packages)
4. **ROS Package Tests (`colcon test`):** `[BLOCKED] colcon test skipped: colcon or build/ not available.`

## 2. Live Gazebo + ROS 2 Probe (`mission_test.launch.py`)
- Exit code `0` (`LIVE_PROBE_DONE`).
- `/tr/odom`: 41 samples received.
- `/tr/estop` + `MissionExecutor`: `SAFETY_ABORTED`, `ESTOP_ACTIVE`, `LAST_CMD=(0.0, 0.0, 0.0)`.
