# Arena Validation Report — Checkpoint 5

1. **Automated Suite (`./scripts/test.sh` in WSL2):** **PASS**
   - `verify_sources.py`: `verified=15, changed=0, missing=0`
   - `validate_schemas.py`: 4 Draft 2020-12 schemas, 4 valid + 4 invalid fixtures, 12 `parameter_registry.yaml` entries
   - `pytest`: **`24 passed in 12.54s`** (including `test_arena_configs_and_zone_uniqueness`, `test_sdf_files_and_model_directories_valid`, `test_object_spawn_remove_reset_and_rejections`, `test_checkpoint_5_scenarios_conform_to_schema`, plus all Checkpoint 1–4 regressions)
2. **Live Gazebo Harmonic Execution Probe (`arena.launch.py` + `ros_gz_sim create`):** **PASS**
   - `robocon_2027_provisional.sdf` launched in Gazebo Harmonic 8.11.0 (`dartsim`, `0.001 s` step).
   - `/clock` bridged and advancing (`sec: 1, nanosec: 584000000`).
   - `earth_block` spawned as `earth_probe_01` via `ros_gz_sim create`: `[ros_gz_sim]: Entity creation successful. (SPAWN_EXIT=0)`.
   - Note: `gz sdf -k` standalone CLI lacks the `GZ_SIM_RESOURCE_PATH` find callback for `model://arena`, whereas `gz sim` resolves `GZ_SIM_RESOURCE_PATH` cleanly at runtime.
3. **ROS Build (`colcon test`):** **BLOCKED** (`colcon` / `python3-colcon-common-extensions` not installed).
