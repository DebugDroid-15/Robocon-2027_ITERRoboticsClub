# Checkpoint 11 — Test Results

## 1. Full Workspace Verification (`./scripts/test.sh`)
Executed in WSL2 Ubuntu 24.04:
1. **Source Integrity Verification:** `verified=15, changed=0, missing=0`.
2. **JSON Schema Validation:** All 4 schemas, fixtures, and 12 `parameter_registry.yaml` entries valid.
3. **`pytest`:** **63 passed in 45.92s** (0 failed, 0 skipped):
   - `mustika_engineering`: 15 passed
   - `mustika_physics`: 3 passed
   - `mustika_control`: 5 passed
   - `mustika_sensors`: 5 passed
   - `mustika_autonomy`: 12 passed
   - `mustika_referee`: 8 passed
   - `mustika_training`: 6 passed (covering 10 modules, 85 exercises, SQLite persistence, session lifecycle, prerequisites, learner isolation, attempt comparison, recommendations, achievements, JSON/CSV exports, and adversarial cases)
   - `tests/unit`: 9 passed (including `test_workspace_metadata.py` asserting 13 packages)
4. **`colcon test`:** `[BLOCKED] colcon test skipped: colcon or build/ not available.`

## 2. Live ROS 2 Training Probe (`TrainingRosNode`)
Executed in WSL2 ROS 2 Jazzy (`TRAINING_ROS_PROBE_OK`, exit code `0`):
- `/training/session_state`: `['COMPLETED', 'COMPLETED']`
- `/training/evaluation`: `['PASSED_WITH_LIMITATIONS', 'PASSED_WITH_LIMITATIONS']`
