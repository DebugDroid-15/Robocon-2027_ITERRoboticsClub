# BR-27 Geometry, URDF, Joint & TF Reference Summary

- **Stowed AABB:** `0.690 × 0.636 × 0.678 m` (SI metres).
- **URDF/Xacro Modules (`src/mustika_br_description/urdf/`):** `br27.urdf.xacro`, `br27_chassis.xacro`, `br27_omni_wheels.xacro`, `br27_elevator.xacro`, `br27_wrist.xacro`, `br27_jaws.xacro`, `br27_front_climber.xacro`, `br27_rear_support.xacro`.
- **TF Root:** `br_base_link` -> `br_chassis_link` -> 4 wheels + gantry/mast/carriage/reach/wrist/jaws + front climber/rollers + 2-stage serial rear support (19 unique links, 18 unique joints, 0 cycles, 0 fabricated `<inertial>` tags).
