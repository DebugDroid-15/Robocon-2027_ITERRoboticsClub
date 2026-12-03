# Checkpoint 10 — Referee Decision Engine

- **Decisions (`decision_logger.py`):** `ACCEPTED`, `REJECTED`, `PENDING_EVIDENCE`, `NEEDS_REVIEW`, `PROVISIONAL`, `INVALID`, `NO_ACTION`.
- **Auditability:** Every `RefereeDecision` logs `decision_id`, `event_id`, `rule_id`, `explanation`, `evidence_considered`, `evidence_rejected`, `rule_version`, `provenance`, and `timestamp_s`.
- **Manual Review (`referee_engine.py`):** `manual_review(event_id, accept, operator_id, reason, sim_time_s)` requires a non-empty `operator_id`.
