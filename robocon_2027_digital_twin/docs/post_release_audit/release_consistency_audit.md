# PRAS-01 — Release Consistency Audit

- `release/manifest.yaml`: `0.12.0-rc1`, `packages_count: 13` — matches `find src -maxdepth 2 -name package.xml` (`13`).
- `release/package_inventory.yaml`: lists all 13 packages accurately.
- `release/scenario_index.yaml`: matches `30` scenario JSONs (`11` CP9 + `11` CP10 + `8` CP6/CP5), `10` modules, `85` exercises.
- `release/dependency_report.md`: accurately lists `colcon`, `rosdep`, `ros-jazzy-gz-ros2-control`, Nav2, and missing Rulebook V1.1 PDFs as missing/blocked.
- `release/checksums/SHA256SUMS`: freshly generated (`564` files).
