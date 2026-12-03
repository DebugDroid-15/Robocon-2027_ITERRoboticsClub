# BR-27 Joint Reference (REP-103)

| Joint Name | Native ID | Type | Axis (REP-103) | Limits (SI) |
|---|---|---|---|---|
| `br_*_wheel_joint` (4×) | — | `continuous` | Configurable (`shaft_bore_candidate` vs `cad_reported_z`) | — |
| `br_mast_joint` | A | `prismatic` | `0 0 1` | `0.0 .. 0.340 m` |
| `br_carriage_joint` | B | `prismatic` | `0 0 -1` | `-0.018 .. 0.445 m` |
| `br_reach_joint` | C | `prismatic` | `-1 0 0` | `-0.185 .. 0.0 m` |
| `br_wrist_joint` | D | `revolute` | `-1 0 0` | `0.0 .. 3.14159 rad` |
| `br_left_jaw_joint` | E | `prismatic` | `0 1 0` | `0.0 .. 0.110 m` |
| `br_right_jaw_joint` | F | `prismatic` | `0 1 0` | `-0.110 .. 0.0 m` |
| `br_front_{left,right}_climb_joint` | — | `prismatic` | `0 0 -1` | `0.0 .. 0.332 m` |
| `br_front_{left,right}_roller_joint` | — | `continuous` | `0 1 0` | — |
| `br_rear_mid_support_joint` | — | `prismatic` | `0 0 -1` | `0.0 .. 0.175 m` |
| `br_rear_lower_support_joint` | — | `prismatic` | `0 0 -1` | `0.0 .. 0.175 m` |
