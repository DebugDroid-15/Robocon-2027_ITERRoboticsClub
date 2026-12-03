# Emergency Stop Design

`SafetySupervisor` starts in `DISARMED`. On `trigger_estop()`:
1. Asserts `ESTOP_ACTIVE` and raises a `CRITICAL` `ESTOP_ACTIVATION` fault.
2. Clears active arbiter commands and calls `backend.emergency_stop_zero()` (zeroes base velocity, disables vacuum).
3. Rejects all non-safety motion commands.
4. `reset_safety()` requires E-stop input released and transitions only to `DISARMED` (explicit `arm()` required; never auto-restarts motion).
*Disclaimer: Simulation-level software safety only; NOT certified hardware safety equipment.*
