# BR-27 Control Design

- **Adapter:** `BR27ControlAdapter` (`/br` namespace, `wheel_axis_mode="shaft_bore_candidate"` configurable).
- **Interlocks:** Joint limits from `br27_joints.yaml`, explicit `climb_authorized=True` required for front/rear climb joints, and high-lift/climb interlock (`br_mast_joint > 0.15 m` forbidden while climbing).
- **Limitations:** Motor torque/speed ratings (`U03`), wheel-axis reconciliation (`U02`), and belt/jaw/climb actuation (`U04`) remain unresolved.
