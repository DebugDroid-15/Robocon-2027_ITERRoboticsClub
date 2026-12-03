# Arena Geometry, Coordinate & Model Architecture

- **Coordinate Frame:** `arena_world` (origin at center of 11×11 m board floor top `z=0.0`; `+X` forward, `+Y` left, `+Z` up).
- **Reusable Arena Model:** `src/mustika_arena/models/arena/{model.config,model.sdf}` (`robocon_2027_arena`, static).
- **Worlds:** `src/mustika_arena/worlds/robocon_2027_provisional.sdf` and `test_arena.sdf` (Gazebo Harmonic SDF 1.9).
- **Physics:** `dartsim`, `max_step_size=0.001 s`, gravity `(0, 0, -9.80665) m/s^2`, provisional `mu=0.6`.
