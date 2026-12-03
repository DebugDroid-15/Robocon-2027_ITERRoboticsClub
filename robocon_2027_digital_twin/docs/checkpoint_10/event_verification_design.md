# Checkpoint 10 — Event Collection, Validation & Evidence Verification

- **Evidence Levels (`event_collector.py`):**
  - `0: COMMAND_REPORTED` (autonomy/robot report — never sufficient for scoring)
  - `1: SENSOR_DETECTED`
  - `2: SIMULATION_PHYSICS_VERIFIED`
  - `3: INDEPENDENTLY_VERIFIED`
- **Validation (`event_validator.py`):** Rejects missing `event_id`, duplicate `event_id` or `dedup_key`, invalid `match_id`, invalid/stale timestamps, unknown robots/objects/zones, robot impersonation (`reporter_robot_id != robot_id`), robot self-scoring attempts, object-type mismatches, and operational ground-truth usage.
- **Verification (`event_verifier.py`):** Enforces `evidence_level >= required_level` and non-empty `evidence_refs`.
