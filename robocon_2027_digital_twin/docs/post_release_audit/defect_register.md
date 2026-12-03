# PRAS-01 — Defect Register

| ID | Severity | Description | Evidence | Impact | Proposed Action | Status |
|---|---|---|---|---|---|---|
| PRAS-D1 | P2 | `release/checksums/SHA256SUMS` was absent in initial `0.12.0-rc1` | `RELEASE_FILES=12` in Phase A | Incomplete release verification manifest | Generated `release/checksums/SHA256SUMS` (564 files) | **RESOLVED** |
| PRAS-D2 | P2 | `system.launch.py mode:=dual_robot` yielded `0` `/clock` samples in 4 s probe window | `task-1294` Probe 4.1 | Dual-robot `/clock` bridge startup latency > 14 s or bridge config check needed | Documented as `PASS WITH LIMITATIONS`; investigate bridge startup timing post-freeze | **OPEN (DEFERRED)** |
| PRAS-D3 | P2 | `control_test.launch.py` moves `-0.8390 m` on `+0.5 m/s` `linear.x` | `task-1294` Probe 4.3 | Sign inversion between `/tr/gz/cmd_vel` and Gazebo odometry frame | Documented; do not alter without CAD/plugin axis verification | **OPEN (PROVISIONAL)** |
| PRAS-D4 | P1 (Env) | `colcon`, `ros-jazzy-gz-ros2-control`, Rulebook V1.1 PDFs missing | `validate_release.sh`, `test.sh` | C++ `ament_cmake` build & official scoring blocked | Maintain `BLOCKED` status; do not install/fabricate | **BLOCKED (EXTERNAL)** |
