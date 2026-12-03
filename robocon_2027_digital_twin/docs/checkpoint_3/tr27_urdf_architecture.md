# TR-27 URDF/Xacro Architecture

Modular Xacro files under `src/mustika_tr_description/urdf/`:
- `tr27.urdf.xacro` (top-level assembly & materials)
- `tr27_chassis.xacro` (`tr_base_link` -> `tr_chassis_link`)
- `tr27_mecanum.xacro` (`tr27_mecanum_wheel` macro for FL, FR, RL, RR)
- `tr27_mast.xacro` (`tr_fixed_mast_link`, `tr_mast_link`)
- `tr27_carriage.xacro` (`tr_carriage_link`)
- `tr27_boom.xacro` (`tr_boom_link`)
- `tr27_wrist.xacro` (`tr_wrist_link`)
- `tr27_end_effector.xacro` (`tr_vacuum_plate_link`, 5 cups, `tr_ball_quill_link`)

**Inertial Policy:** All `<inertial>` tags are intentionally omitted because physical mass and inertia are `UNRESOLVED` (CAD 97.0098 kg is generic `Steel` diagnostic only).
