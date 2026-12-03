# TR-27 Physics Readiness Assessment

| Mode | Status | Blocker / Condition |
|---|---|---|
| Visual-only | **READY** | All 17 links, 16 joints, and TF tree validated |
| Kinematic demonstration | **READY** | Prismatic/revolute limits & wheel joints defined in REP-103 |
| Physics-provisional | **BLOCKED** | Physical mass/inertials (`U01`) and `gz_ros2_control` not yet available; `<inertial>` omitted intentionally |
| Calibrated candidate | **BLOCKED** | Requires measured weights, powertrain curves (`U03`), vacuum seal/pump data (`U05`), and anisotropic contact plugin (Checkpoint 6) |
