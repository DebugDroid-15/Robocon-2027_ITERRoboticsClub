# TR-27 Validation Report — Checkpoint 3

Executed `./scripts/test.sh` in WSL2 `Ubuntu 24.04.4 LTS` (`exit 0`):

1. **Source Integrity (`verify_sources.py`):** **PASS** (`verified=15, changed=0, missing=0`).
2. **JSON Schema Validation (`validate_schemas.py`):** **PASS** (4 Draft 2020-12 schemas, 4 valid fixtures, 4 invalid rejections, 12 `parameter_registry.yaml` entries).
3. **Python Unit & URDF Tests (`pytest`):** **PASS** (**`18 passed in 11.96s`**), including:
   - `test_tr27_urdf_links_joints_and_tf_tree`: Xacro expansion (`tr27.urdf.xacro`), 17 unique links, 16 unique joints, single root `tr_base_link`, zero fabricated `<inertial>` tags, 5 separate vacuum cup links + independent `tr_ball_quill_link`.
   - `test_tr27_configs_and_mecanum_kinematics_integration`: Parameterized `MecanumDriveKinematics` round-trip check.
   - `test_ros_package_metadata_and_uniqueness`: Verified 5 unique ROS 2 packages.
4. **ROS Build (`colcon test`):** **BLOCKED** (`colcon` / `python3-colcon-common-extensions` not installed).
