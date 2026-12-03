# Checkpoint 10 — ROS 2 Integration & Operator Interface

- **ROS 2 Bridge (`ros_bridge.py`):** `RefereeRosNode` publishes `/match/state`, `/match/clock`, `/match/score`, `/match/referee_decisions` and subscribes to `/br/match_events` and `/tr/match_events`, remaining process-independent from `mustika_autonomy`.
- **Launch Files:** `referee.launch.py`, `match.launch.py`, `practice_match.launch.py`, `dual_robot_match.launch.py`.
- **Operator UI (Phase 14):** No web/dashboard UI framework exists in the current workspace; the ROS 2 topic/service contract and `manual_review()` API are implemented and documented, while a graphical dashboard is deferred without blocking the referee core.
