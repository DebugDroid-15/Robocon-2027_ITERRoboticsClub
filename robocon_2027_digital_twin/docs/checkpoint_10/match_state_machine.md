# Checkpoint 10 — Match State Machine & Clock

- **States (`match_state.py`):** `CREATED -> READY -> PRE_MATCH_CHECK -> ARMED -> MATCH_RUNNING -> MATCH_PAUSED -> MATCH_RESUMED -> MATCH_COMPLETED`, plus exceptional/terminal `ABORTED`, `DISQUALIFIED`, `FAULTED`, `INVALID`.
- **Simulation-Time Clock (`match_clock.py`):** Tracks `elapsed_s` and `remaining_s` from simulation timestamps (`step(sim_time_s)`), freezing elapsed time while paused and triggering `MATCH_COMPLETED` when `elapsed_s >= duration_s`.
- **Provisional Duration:** Uses configurable `120.0s` provisional practice duration (`duration_provenance: PROVISIONAL`) because Official Rulebook V1.1 is unavailable.
