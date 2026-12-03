# TR-27 Kinematics Integration

- `src/mustika_tr_description/config/tr27_geometry.yaml` feeds `wheelbase_m=0.354`, `track_width_m=0.600`, `wheel_radius_m=0.076` into `mustika_engineering.kinematics.MecanumDriveKinematics.from_dimensions()`.
- **Distinction:** Round-trip FK/IK tests validate the mathematical model using the parameterized dimensions; physical roller slip, motor polarity, and CAD pattern repairs remain **unresolved**.
