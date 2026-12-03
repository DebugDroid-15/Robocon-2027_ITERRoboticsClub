# Unresolved TR-27 Parameters — Checkpoint 3

1. **Physical Mass & Inertials (`U01`):** `TR_PHYSICAL_MASS_KG` and per-link inertia tensors remain `null` / `UNRESOLVED`.
2. **Per-Link v3 Meshes (`U01`):** No STEP/STL/OBJ/DAE meshes on disk; using `PROVISIONAL_PROXY` boxes/cylinders.
3. **Mecanum Roller Topology (`U02`):** Timeline 286/294 pattern failures; simplified cylindrical wheel proxies used.
4. **Lift Powertrain & Drive Maps (`U03`, `U05`):** Joint `effort` and `velocity` limits are `0.0` schema placeholders; actual motor/gearbox ratings unresolved.
5. **Vacuum Seal Area & Pump Curve (`U05`):** 4× Ø38 mm cups and 1× Ø78 mm bellows represented geometrically; effective seal area and leakage unresolved.
6. **Ball Quill Stroke (`U05`):** `0.080 m` travel in `tr_ball_quill_joint` is `PROVISIONAL_PROXY` / `UNRESOLVED`.
