# Checkpoint 12 — System Architecture

The MUSTIKA ROBOCON 2027 Digital Twin integrates 13 packages across 6 layers:
1. **Models & Arena (CP2–CP5):** `mustika_engineering`, `mustika_tr_description`, `mustika_br_description`, `mustika_arena`.
2. **Physics & Control (CP6–CP7):** `mustika_physics`, `mustika_control` (`SafetySupervisor`, `DISARMED` default, E-stop latching).
3. **Sensors & Autonomy (CP8–CP9):** `mustika_sensors`, `mustika_autonomy` (`/br/autonomy`, `/tr/autonomy`, zero ground-truth operational leakage).
4. **Referee & Training (CP10–CP11):** `mustika_referee` (`provisional_test_v1`, `OFFICIAL SCORING UNAVAILABLE`), `mustika_training` (10 modules, 85 exercises, SQLite3).
5. **Bringup & Dashboard (CP1/CP12):** `mustika_bringup/launch/system.launch.py`, `web_dashboard/backend/training_server.py`, `web_dashboard/frontend/index.html`.
