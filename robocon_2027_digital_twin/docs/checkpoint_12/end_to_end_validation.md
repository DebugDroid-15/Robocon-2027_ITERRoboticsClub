# Checkpoint 12 — End-to-End Validation

## 1. Level A — Software & Unit Validation
- `./scripts/test.sh`: **63 / 63 passed in 62.01s** across all packages (`mustika_engineering`, `mustika_physics`, `mustika_control`, `mustika_sensors`, `mustika_autonomy`, `mustika_referee`, `mustika_training`, `tests/unit`).
- `./scripts/validate_release.sh`: Exit code `0`, `verify_sources.py` `verified=15, changed=0, missing=0`, all 4 JSON schemas and 12 `parameter_registry.yaml` entries valid.

## 2. Level B — Live Gazebo Harmonic & ROS 2 Integration Probes
- **Dual-Robot Unified Bringup (`system.launch.py mode:=dual_robot`):**
  - Started in `9475 ms`; `/clock` verified (`DUAL_CLOCK_SAMPLES=5`, `CLOCK_RANGE=(0.002, 0.006)`).
  - Clean shutdown verified (`ORPHANS_AFTER_SHUTDOWN=0`).
- **Live Control & Odometry Displacement (`control_test.launch.py`):**
  - Published `/tr/gz/cmd_vel` (`vx = 0.5 m/s`): received `21` `/tr/odom` messages and `26` `/tr/joint_states` messages.
  - Observed live Gazebo displacement: `X0 = 0.0000`, `X1 = -0.5775`, `DELTA_X = -0.5775 m`.
  - Clean shutdown verified (`FINAL_ORPHANS=0`).
- **Dashboard HTTP/JSON Probe (`web_dashboard/backend/training_server.py`):**
  - `GET /`: `200 OK`, `DASHBOARD_HTML_OK=True`.
  - `GET /api/status`: `200 OK`, `release_version=0.12.0-rc1`, `modules_count=10`, `exercises_count=85`.

## 3. Level C — Physical Hardware Validation
- **Status:** `NOT PERFORMED`.
