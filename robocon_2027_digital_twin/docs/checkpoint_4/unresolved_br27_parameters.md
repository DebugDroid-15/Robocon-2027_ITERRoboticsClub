# Unresolved BR-27 Parameters — Checkpoint 4

1. **Physical Mass & Inertials (`U01`):** `BR_PHYSICAL_MASS_KG` (`106.2083 kg` CAD card diagnostic only) and link inertials remain `null` / `UNRESOLVED`.
2. **Per-Link v3 Meshes (`U01`):** No STEP/STL/OBJ/DAE meshes on disk; using `PROVISIONAL_PROXY` primitives.
3. **Wheel-Axis Discrepancy (`U02`):** CAD `(0, 0, 1)` vs horizontal shaft bores `(±0.70711, ±0.70711, 0)` classified `CONFLICTING_EVIDENCE`.
4. **Motor/Driver Mismatch (`U03`):** `TEAM-BR` 24V CAN RMCS-2253 vs RMCS-225X 11–15V step/direction manual unresolved.
5. **Belt, Jaw & Climb Specs (`U04`):** `5:1` reducer label, belt reeving/pretension/brake, 16 mm cylinder-to-jaw linkage ratio, and climb actuator forces/holding remain `UNRESOLVED`.
