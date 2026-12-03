# Test Report — Checkpoint 2

Executed `./scripts/test.sh` in WSL2 `Ubuntu 24.04.4 LTS`:

1. **Source Integrity (`verify_sources.py`):** **PASS** (`verified=15, changed=0, missing=0`).
2. **JSON Schema Validation (`validate_schemas.py`):** **PASS** (4 Draft 2020-12 schemas, 4 valid fixtures, 4 invalid rejections, 12 `parameter_registry.yaml` entries).
3. **Python Unit Tests (`pytest`):** **PASS** (`16 passed in 11.63s`):
   - `test_units_and_math.py` (3 tests)
   - `test_kinematics.py` (4 tests)
   - `test_dynamics_and_mechanisms.py` (2 tests)
   - `test_pneumatics_vacuum_stability.py` (3 tests)
   - `test_provenance.py` (1 test)
   - `test_robot_models.py` (2 tests)
   - `test_workspace_metadata.py` (1 test)
4. **ROS Package Tests (`colcon test`):** **BLOCKED** (`colcon` / `python3-colcon-common-extensions` not installed).
