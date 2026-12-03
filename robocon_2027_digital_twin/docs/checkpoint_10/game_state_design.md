# Checkpoint 10 — Game State & Object Lifecycle

- **CP5 Integration (`object_registry.py`):** Loads valid object types (`earth_block`, `sky_block`, `mustika_ball`) from `mustika_arena/config/game_object_registry.yaml` and zones from `arena_zones.yaml`.
- **Lifecycle (`ObjectLifecycleState`):** `AVAILABLE -> DETECTED -> APPROACHED -> INTERACTION_ATTEMPTED -> INTERACTION_VERIFIED -> TRANSPORTED -> PLACEMENT_ATTEMPTED -> PLACEMENT_VERIFIED`, plus `LOST`, `UNKNOWN`, `DAMAGED`, `INVALID`, `CONFLICTING`, `RELEASED`.
- **State Separation (`game_state.py`):** Distinguishes `robot_reported_state` from `record_independent_observation()` and flags `CONFLICTING` if an object appears > 1.0 m apart within <= 0.1 s.
