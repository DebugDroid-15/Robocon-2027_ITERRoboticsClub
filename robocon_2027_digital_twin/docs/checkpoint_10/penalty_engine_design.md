# Checkpoint 10 — Penalty Engine Design

- **Official Penalty Schedule:** Disabled (`UNRESOLVED`) while Official Rulebook V1.1 PDF is missing.
- **Configurable Penalty Pipeline (`penalty_engine.py`):** Evaluates `BOUNDARY_VIOLATION`, `RESTRICTED_ZONE_ENTRY`, and `SAFETY_VIOLATION` triggers against `penalty_rules.yaml`, recording `PenaltyRecord` with `severity`, `score_delta`, `match_state_effect`, `robot_state_effect`, and `provenance`.
