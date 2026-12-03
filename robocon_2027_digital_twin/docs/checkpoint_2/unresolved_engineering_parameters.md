# Unresolved Engineering Parameters — Checkpoint 2

The following parameters remain `null` / `UNRESOLVED` and are explicitly guarded by `BR27Model` and `TR27Model`:

| Robot | Parameter / Issue | Source Gap | Impact on Checkpoint 2 |
|---|---|---|---|
| BR-27 | `BR_PHYSICAL_MASS_KG` (CAD Steel-card `106.2083 kg` nonphysical) | U01 | Mass/inertia/stability queries raise `UnresolvedParameterError` |
| BR-27 | Wheel joint axis `(0,0,1)` vs horizontal shaft bores | U02 | `OmniDriveKinematics` requires explicit axis/rolling direction config |
| BR-27 | `BR_DRIVE_MOTOR_STALL_TORQUE_NM` (24V CAN vs 11–15V mismatch) | U03 | Rated drive dynamics blocked |
| BR-27 | 16 mm cylinder-to-jaw linkage ratio & pneumatic operating pressure | U04 | `jaw_force_from_actuator_n` / `compute_jaw_force` raise `UnresolvedParameterError` unless supplied explicitly |
| TR-27 | `TR_PHYSICAL_MASS_KG` (CAD Steel-card `97.0098 kg` nonphysical) | U01 | Mass/inertia/stability queries raise `UnresolvedParameterError` |
| TR-27 | Mecanum roller pattern failures (timeline 286/294) | U02 | `MecanumDriveKinematics` uses parameterized ideal rollers only |
| TR-27 | `TR_VACUUM_EFFECTIVE_AREA_M2` & vacuum pump curve | U05 | `estimate_vacuum_holding` requires explicit `delta_P` and `efficiency_factor`; `measured_gripping_force_n` stays `None` |
