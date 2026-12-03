# BR-27 Validation Report — Checkpoint 4

Executed `./scripts/test.sh` in WSL2 `Ubuntu 24.04.4 LTS` (`exit 0`):

1. **Source Integrity (`verify_sources.py`):** **PASS** (`verified=15, changed=0, missing=0`).
2. **JSON Schema Validation (`validate_schemas.py`):** **PASS** (4 Draft 2020-12 schemas, 4 valid + 4 invalid fixtures, 12 `parameter_registry.yaml` entries).
3. **Python Unit & URDF Tests (`pytest`):** **PASS** (**`20 passed in 18.18s`**), including:
   - `test_br27_urdf_links_joints_and_tf_tree` (19 unique links, 18 unique joints, single root `br_base_link`, zero fabricated `<inertial>`, independent jaws, front climb + rollers, 2-stage serial rear support).
   - `test_br27_wheel_axis_mode_configurability_and_omni_kinematics` (verified both `cad_reported_z` and `shaft_bore_candidate` modes + `OmniDriveKinematics` integration).
   - Regression: all Checkpoint 1, 2, and 3 TR-27 tests passed.
4. **ROS Build (`colcon test`):** **BLOCKED** (`colcon` / `python3-colcon-common-extensions` not installed).
