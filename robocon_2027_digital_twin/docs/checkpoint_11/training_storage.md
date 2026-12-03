# Checkpoint 11 — Training Storage & Reporting

- `TrainingHistoryStore` (`training_history.py`) persists sessions, metrics, evaluation status, and evidence levels in SQLite3.
- `report_generator.py` exports JSON and CSV reports with `simulation_limitations` and rejects incomplete/active sessions (`IncompleteReportError`).
