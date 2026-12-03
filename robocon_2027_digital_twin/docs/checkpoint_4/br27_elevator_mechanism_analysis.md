# BR-27 Elevator Mechanism Analysis

- **Architecture:** Fixed gantry (`380×153×586 mm`), moving cascade mast (Joint A `0..0.340 m` `+Z`), carriage (Joint B `-0.018..0.445 m` `-Z`).
- **Unresolved Items (`U04`):** `5:1` reducer label is concept-only; belt routing, reeving mechanical advantage, pretension, and fail-safe brake holding are **unresolved**. Generic `belt_drive.py`, `pulley_system.py`, and `elevator.py` handle calculations when explicit parameters are supplied.
