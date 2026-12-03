# Object Spawning, Robot Integration & Scenario Reference

- **Spawner (`src/mustika_arena/mustika_arena/spawner.py`):** `ObjectSpawnManager` validates model names against `game_object_registry.yaml`, validates 6-DOF poses within arena bounds, prevents duplicate entity IDs, and executes `ros2 run ros_gz_sim create` / `gz service /world/.../remove` / `reset`.
- **Launch Files (`src/mustika_arena/launch/`):**
  - `arena.launch.py` (arena + single `/clock` bridge)
  - `spawn_br27.launch.py` (`/br` namespace)
  - `spawn_tr27.launch.py` (`/tr` namespace)
  - `dual_robot_arena.launch.py` (combined arena + BR-27 + TR-27)
- **Scenarios (`data/scenarios/`):** `empty_arena.json`, `br27_arena_spawn.json`, `tr27_arena_spawn.json`, `dual_robot_spawn.json`, `object_placement_test.json` (all validated against `schemas/scenario.schema.json`).
