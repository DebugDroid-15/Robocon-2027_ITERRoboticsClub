# BR-27 Wheel-Axis Reconciliation

- **Discrepancy:** Live CAD wheel joints report `(0, 0, 1)` (vertical), whereas physical wheel shaft bores are horizontal diagonals: `FR (0.70711, -0.70711, 0)`, `FL (-0.70711, -0.70711, 0)`, `RL (-0.70711, 0.70711, 0)`, `RR (0.70711, 0.70711, 0)` in Fusion coordinates.
- **Classification:** **`CONFLICTING_EVIDENCE`** (cannot be silently resolved without physical wheel/shaft assembly check `U02`).
- **Implementation:** `br27_omni_wheels.xacro` exposes `wheel_axis_mode` (`shaft_bore_candidate` vs `cad_reported_z`) as a configurable parameter, defaulting to `shaft_bore_candidate` in REP-103 while keeping the wheel model labeled `PROVISIONAL`.
