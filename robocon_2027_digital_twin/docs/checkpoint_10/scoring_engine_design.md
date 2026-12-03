# Checkpoint 10 — Scoring Engine Design

- **Official Rules:** Disabled (`OFFICIAL SCORING UNAVAILABLE`) while Official Rulebook V1.1 PDF is missing.
- **Provisional Test Ruleset (`provisional_test_v1`):** Synthetic values (`+10` verified pickup, `+20` verified placement) used strictly for software-pipeline verification when `allow_provisional_scoring=True`.
- **Transactions (`scoring_engine.py`):** Idempotent `ScoreTransaction` records keyed by `event_id` with `rule_id`, `rule_version`, `score_delta`, `previous_score`, `updated_score`, `verification_level`, `provenance`, and `recalculate_from_transactions()`.
