# Checkpoint 10 — Test Results

## 1. Full Workspace Verification (`./scripts/test.sh`)
Executed in WSL2 Ubuntu 24.04:
1. **Source Integrity Verification:** `verified=15, changed=0, missing=0`.
2. **JSON Schema Validation:** All 4 schemas, fixtures, and 12 `parameter_registry.yaml` entries valid.
3. **`pytest`:** **57 passed in 43.49s** (0 failed, 0 skipped):
   - `mustika_engineering`: 15 passed
   - `mustika_physics`: 3 passed
   - `mustika_control`: 5 passed
   - `mustika_sensors`: 5 passed
   - `mustika_autonomy`: 12 passed
   - `mustika_referee`: 8 passed (covering all 15 mandatory adversarial cases, CP5/CP7/CP8/CP9 integration, replay, and 11 scenario JSONs)
   - `tests/unit`: 9 passed (including `test_workspace_metadata.py` asserting 12 packages)
4. **`colcon test`:** `[BLOCKED] colcon test skipped: colcon or build/ not available.`

## 2. Live ROS 2 Referee Probe (`RefereeRosNode`)
Executed in WSL2 ROS 2 Jazzy (`PROBE_OK`, exit code `0`):
- `/match/state`: `['MATCH_RUNNING', 'MATCH_RUNNING']`
- `/match/score`: `[10, 10]` (provisional test score)
- `official_scoring_status`: `OFFICIAL SCORING UNAVAILABLE`
