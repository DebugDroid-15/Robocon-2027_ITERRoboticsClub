# Checkpoint 11 — Session Management

`SessionManager` (`session_manager.py`) manages `TrainingSession` states: `CREATED -> READY -> RUNNING -> PAUSED -> COMPLETED` plus `FAILED`, `ABORTED`, `BLOCKED`, `INVALID`, with `create`, `mark_ready`, `start`, `pause`, `resume`, `restart`, `end`, and `abort`.
