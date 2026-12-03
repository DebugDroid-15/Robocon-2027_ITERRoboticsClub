# BR-27 Climbing Mechanism Analysis

- **Front Climber:** Fixed frame + left/right front carriages (`0..0.332 m` `-Z`) + passive Ø48 mm landing rollers.
- **Rear Support:** Two-stage **serial** mechanism (`br_rear_mid_support_link` -> `br_rear_lower_support_link`, `0..0.175 m` each `-Z`), NOT four independent rear actuators.
- **Safety Interlock:** Combined mast+climb pose (`1490.69 mm` span in `BR_checks.json`) is unsafe/unreleased and flagged in `br27_limits.yaml`. Climb actuator forces & holding remain **unresolved**.
