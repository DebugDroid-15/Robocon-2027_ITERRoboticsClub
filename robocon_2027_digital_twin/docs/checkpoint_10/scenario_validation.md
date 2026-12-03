# Checkpoint 10 — Scenario Validation

All 11 scenario JSONs in `src/mustika_referee/scenarios/` (`practice_match.json`, `br27_match.json`, `tr27_match.json`, `dual_robot_match.json`, `object_scoring_test.json`, `invalid_event_test.json`, `duplicate_event_test.json`, `penalty_test.json`, `match_timeout_test.json`, `safety_violation_test.json`, `match_replay_test.json`) were validated by `test_all_11_referee_scenarios_valid_json` (`ruleset_id == "provisional_test_v1"`, `provenance == "PROVISIONAL"`).

Adversarial and functional scenario behaviours verified in `src/mustika_referee/test/test_referee.py`:
- Unverified self-reported pickup/placement (`PENDING_EVIDENCE`, score=0)
- Official scoring blocked (`OFFICIAL SCORING UNAVAILABLE`)
- Duplicate pickup & placement rejection (`REJECTED`, idempotent score)
- Object identity mismatch, stale observation, robot impersonation, self-scoring attempt (`INVALID`)
- Simultaneous multi-location object conflict (`CONFLICTING` / `INVALID`)
- Match pause/resume & timeout (`MATCH_COMPLETED`)
- E-stop during match (`SAFETY_VIOLATION` + `ABORTED` + CP7 `ESTOP_ACTIVE`)
- Deterministic JSONL replay & ledger tamper detection
