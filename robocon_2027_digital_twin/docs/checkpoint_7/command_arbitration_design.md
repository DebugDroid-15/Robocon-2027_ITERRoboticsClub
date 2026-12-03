# Command Arbitration Design

`CommandArbiter` (`src/mustika_control/mustika_control/arbiter.py`) enforces single-active-source control with priority `ESTOP (100) > SAFETY_SUPERVISOR (80) > AUTONOMY (50) > TELEOP (30) > TEST_DIAGNOSTIC (10)`, TTL expiry (`0.5 s` provisional), and full handover logging.
