# Checkpoint 11 — Exercise Framework

Every exercise in `exercise_registry.yaml` defines `exercise_id`, `module_id`, `title`, `robot_compatibility`, `difficulty`, `eval_type`, and `evaluation` criteria. `SimulationAdapter` dispatches each `eval_type` to real CP2–CP10 code without fabricating telemetry, returning `BLOCKED` for unavailable live streams (`SENS_008`).
