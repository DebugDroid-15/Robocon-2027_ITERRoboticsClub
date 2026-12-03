# JSON Schema Specification — Checkpoint 1

All schemas use **JSON Schema Draft 2020-12** and are stored in `schemas/`.

1. **`common.schema.json`**: Defines `$defs` for `si_unit` (strict SI enum), `robot_id` (`br`, `tr`, `shared`, `arena`), `evidence_status` (8 classifications), `validation_status`, `simulation_mode`, `source_reference`, `iso_timestamp`, and `error_code`.
2. **`parameter.schema.json`**: Enforces `parameter_id`, `parameter_name`, `description`, `value` (nullable for unresolved), `unit`, `source`, `source_revision`, `confidence`, `validation_status`, `timestamp`, `robot_association`, and `parameter_category`. `additionalProperties: false`.
3. **`scenario.schema.json`**: Enforces `scenario_id`, `scenario_name`, `robot_selection`, `initial_conditions`, `physics_profile`, `parameter_profile`, `random_seed`, `simulation_settings` (`step_size_s > 0`, `time_budget_s > 0`, `gui`), `success_criteria`, `failure_criteria`, and `expected_events`.
4. **`batch_result.schema.json`**: Enforces `run_id`, `scenario_id`, `start_timestamp`, `end_timestamp`, `simulation_mode`, `robot_configuration`, `metrics`, `events`, `test_results` (`PASS`/`FAIL`/`BLOCKED`), `faults`, `data_completeness`, and `provenance`.

Validation is executed by `scripts/validate_schemas.py` against `tests/fixtures/valid_fixtures.json`, `tests/fixtures/invalid_fixtures.json`, and `data/parameters/parameter_registry.yaml`.
