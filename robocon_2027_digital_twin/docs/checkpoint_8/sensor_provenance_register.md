# Sensor Provenance Register & Known Limitations

- All sensor parameters in `src/mustika_sensors/config/*.yaml` are explicitly labeled `PROVISIONAL` / `TIER_2_PHYSICS_SIMULATED` or `TIER_1_SYNTHETIC_SENSOR`.
- **Unresolved (`U06`):** Physical sensor BOM, CAD-to-sensor optical extrinsics, actual encoder PPR, IMU noise/bias curves, and camera calibration matrices.
- **Ground-Truth Isolation:** `PlanarEKFLocalizer` and `SensorFusionPipeline` never receive Gazebo ground-truth poses.
