# Checkpoint 12 — Test Results

- `./scripts/validate_release.sh`: Exit code `0` (`verified=15, changed=0, missing=0`, schemas valid, `colcon` marked `[BLOCKED-OPTIONAL]`).
- `./scripts/test.sh`: **63 passed in 62.01s** (`0` failed, `0` skipped); `colcon test` `[BLOCKED]`.
- Live Gazebo `system.launch.py mode:=dual_robot`: Exit code `0`, `/clock` verified, `0` orphans.
- Live Gazebo `control_test.launch.py`: Exit code `0`, `21` `/tr/odom` samples, `DELTA_X=-0.5775 m`, `26` `/tr/joint_states` samples, `0` orphans.
- Live Dashboard `HTTPServer` probe: `GET /` and `GET /api/status` `200 OK`.
