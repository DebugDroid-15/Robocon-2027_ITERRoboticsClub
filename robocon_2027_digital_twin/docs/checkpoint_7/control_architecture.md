# Control Architecture — Checkpoint 7

Independent namespaced pipelines (`/br/`, `/tr/`):
- **Validation (`validation.py`):** Rejects `NaN`/`Inf`, wrong `robot_id`, unknown source, stale timestamps, invalid mode, out-of-range velocities, and commands while `DISARMED`/`ESTOP_ACTIVE`/blocking fault.
- **Arbitration (`arbiter.py`):** Deterministic priority (`ESTOP 100 > SAFETY_SUPERVISOR 80 > AUTONOMY 50 > TELEOP 30 > TEST_DIAGNOSTIC 10`), single active source, handover logging, TTL expiry.
- **Safety & Watchdog (`safety.py`):** `SafetySupervisor` (`DISARMED` startup, `ESTOP_ACTIVE` latch, reset requires input release + explicit re-arm) and `Watchdog` (command/feedback/clock freshness, paused-sim safe).
- **Faults (`faults.py`):** `FaultManager` with severity (`WARNING`, `STOP`, `CRITICAL`), latching, and critical reset authorization.
- **Interlocks (`interlocks.py`):** BR-27 & TR-27 joint limits, climb authorization, high-lift/climb interlock, TR vacuum/quill exclusion.
- **Backend Abstraction (`adapters.py`, `ros_node.py`):** `ControlBackend` decouples safety/control from native Gazebo Harmonic + `ros_gz_bridge` (`RosGzBridgeBackend`) and `MockControlBackend`.
