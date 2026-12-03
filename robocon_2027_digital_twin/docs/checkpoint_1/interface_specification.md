# ROS 2 Interface Specification — `mustika_interfaces`

All interfaces use explicit SI units (`m`, `rad`, `kg`, `s`, `N`, `N*m`, `Pa`, `V`, `A`, `W`, `J`, `K`, `kg/s`), `std_msgs/Header` for sample/event records, `uint64 epoch` for reset isolation, `uint8 evidence_tier`, and `uint32 validity_mask`. Missing/unresolved numeric fields MUST clear their `validity_mask` bit rather than using `0.0` as a sentinel.

## Messages (`msg/`)
- `RobotStatus.msg`: Per-robot (`br` or `tr`) control mode, mission phase, drive readiness, e-stop latch, referee freeze flag, interlock mask, fault mask, and local observation ID.
- `PowerState.msg`: Electrical bus `voltage_v`, `current_a` (+ = discharge), `power_w`, `energy_j`, `soc_fraction` `[0,1]`, `temperature_k`, and `validity_mask`.
- `FluidState.msg`: Pneumatic (BR) or Vacuum (TR) state with explicit `is_vacuum_circuit`, absolute pressures (`supply_absolute_pa`, `chamber_a_absolute_pa`, `chamber_b_absolute_pa`, `ambient_absolute_pa`), `vacuum_differential_pa`, `mass_flow_kg_s`, `inferred_force_n`, `seal_detected`, and `leak_fault`.
- `LimitState.msg`: Joint end-stop telemetry (`joint_id`, `measured_position` in `m` or `rad`, lower/upper limit flags, `position_valid`, `debounced`).
- `MatchState.msg`: Observer-only referee state (`rule_profile_hash`, `phase`, `elapsed_time`, `remaining_time`, `red_score`, `blue_score`, Sanctuary Mandate flags, `competition_eligible`, `cutoff_active`).
- `MatchEvent.msg`: Deterministic rule event (`event_id`, `team_id`, `robot_id`, `object_id`, `zone_id`, `rule_reference`, `transition`, `reason`, `score_delta`, `event_pose`, `contact_evidence_ids`).

## Services (`srv/`)
- `ResetScenario.srv`: Simulation-only reset (`scenario_id`, `mode_id`, `profile_id`, `seed`, `requested_epoch`, `record_bag` → `accepted`, `new_epoch`, `run_id`, `outcome_code`, `artifact_reference`, `message`).

## Actions (`action/`)
- `Manipulate.action`: Tool endpoint `/<r>/manipulate` for BR jaw/wrist and TR vacuum/quill/roll operations.
- `Climb.action`: BR-27 climb endpoint `/br/climb` with support contact, stability margin, and interlock feedback.
- `RunScenario.action`: Simulation orchestration endpoint `/scenario/run` (never exposed to competition autonomy).
