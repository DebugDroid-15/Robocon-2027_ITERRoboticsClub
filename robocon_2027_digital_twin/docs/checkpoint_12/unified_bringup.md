# Checkpoint 12 — Unified Bringup

Entry point: `src/mustika_bringup/launch/system.launch.py`
Supported `mode` values:
- `arena`: Launches `mustika_arena/launch/arena.launch.py`.
- `br_only`: Launches arena + `spawn_br27.launch.py`.
- `tr_only`: Launches arena + `spawn_tr27.launch.py`.
- `dual_robot`: Launches `mustika_arena/launch/dual_robot_arena.launch.py` (both robots in one shared world).
- `practice_match`: Launches `dual_robot_arena.launch.py` + `referee.launch.py` + `training.launch.py`.
Default `gui:=false` (headless).
