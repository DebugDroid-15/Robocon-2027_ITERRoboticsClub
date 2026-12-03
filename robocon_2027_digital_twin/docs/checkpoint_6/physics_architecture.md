# Physics Architecture & Fidelity Register

## Architecture (`src/mustika_physics/`)
- **Configs (`config/`):** `physics_profiles.yaml`, `contact_parameters.yaml`, `br27_physics.yaml`, `tr27_physics.yaml`, and 5 bench configs.
- **Worlds (`worlds/`):** 8 isolated Gazebo Harmonic SDF 1.9 bench worlds (`dartsim`, `0.001 s` step, `gz-sim-contact-system`).
- **Framework (`mustika_physics/`):** `bench_manager.py`, `experiment_runner.py`, `measurements.py`, `metrics.py`, `provenance.py`, `validation.py`.
- **Results (`results/checkpoint_6/`):** Machine-readable `*_result.json` and `*_metrics.csv` per bench.

## Fidelity Classification
All 8 Checkpoint 6 benches are classified **`TIER 1 — SYNTHETIC FIXTURE`**. No Tier 3 (Calibrated) or Tier 4 (Validated) claims are made because physical mass (`U01`), motor curves (`U03`), floor/object friction (`U03/U08`), jaw linkage (`U04`), and vacuum seal/pump data (`U05`) remain unresolved.
