# PRAS-01 — Independent Verification

1. **Source Integrity (`verify_sources.py`):** `Summary: verified=15, changed=0, missing=0` (`Robocon/` untouched).
2. **Release Validator (`./scripts/validate_release.sh`):** Exit code `0`, Python `3.12.3`, ROS 2 Jazzy detected, Gazebo `/usr/bin/gz` detected, `colcon` reported `[BLOCKED-OPTIONAL]`, all 4 JSON schemas and 12 `parameter_registry.yaml` entries valid.
3. **Regression Suite (`./scripts/test.sh`):** **63 passed in 145.45s (0:02:25)**, `0` failed, `0` skipped; `colcon test` `[BLOCKED]`.
4. **Dashboard Verification (`training_server.py` + `index.html` + SQLite3):**
   - `GET /` -> `200` (`2094` bytes)
   - `GET /api/status` -> `200` (`release_version: 0.12.0-rc1`, `modules_count: 10`, `exercises_count: 85`, `sessions_count: 1`, `official_scoring_status: OFFICIAL SCORING UNAVAILABLE`)
   - `GET /api/modules` -> `200`, `GET /api/exercises` -> `200`, `GET /api/sessions` -> `200`, `GET /api/unknown` -> `404`.
