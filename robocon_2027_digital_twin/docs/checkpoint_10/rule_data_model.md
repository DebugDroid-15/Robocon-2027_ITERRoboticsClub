# Checkpoint 10 — Rule Data Model & Provenance

- **Package:** `src/mustika_referee/`
- **Provenance Classifications (`rule_provenance.py`):** `OFFICIAL_VERIFIED`, `SOURCE_DERIVED`, `PROVISIONAL`, `UNRESOLVED`, `DISABLED`.
- **Governance:** `RuleRegistry` (`rule_registry.py`) and `validate_registry` (`rule_validator.py`) enforce that `PROVISIONAL` and `UNRESOLVED` rules can never enter an `official` ruleset and `UNRESOLVED` rules can never be enabled.
- **Configs:** `competition.yaml`, `match_config.yaml`, `game_object_rules.yaml`, `scoring_rules.yaml`, `penalty_rules.yaml`, `robot_constraints.yaml`, `match_phases.yaml`, `referee_config.yaml`, `event_verification.yaml`, `rule_provenance.yaml`.
