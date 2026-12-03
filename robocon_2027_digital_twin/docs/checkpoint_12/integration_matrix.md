# Checkpoint 12 — Integration Matrix

| Subsystem A | Subsystem B | Interface | Test Performed | Evidence | Status |
|---|---|---|---|---|---|
| Robot descriptions (CP3/CP4) | Gazebo Harmonic | URDF/SDF | `test_br27_description.py`, `test_tr27_description.py`, `system.launch.py mode:=dual_robot` | Dual-robot world + `/clock` verified | `PASS WITH LIMITATIONS` |
| Gazebo Harmonic | Sensors (CP8) | `ros_gz_bridge` | CP8 & CP12 live probes | RGB & Depth 320×240 verified; IMU/LiDAR 0 samples in live probe | `PASS WITH LIMITATIONS` |
| Sensors (CP8) | Perception & Localization | `ObjectDetection`, `SensorFusionPipeline` | `test_sensors_localization_perception.py`, `test_autonomy.py` | 5/5 CP8 + 12/12 CP9 unit/integration tests | `PASS WITH LIMITATIONS` |
| Autonomy (CP9) | Control & Safety (CP7) | `AutonomySafetyAdapter`, `CommandSource.AUTONOMY` | `test_autonomy.py`, `control_test.launch.py` | E-stop blocks re-arm; live `/tr/gz/cmd_vel` moved `/tr/odom` `-0.5775 m` | `PASS WITH LIMITATIONS` |
| Mission (CP9) | Referee (CP10) | `CompetitionEvent`, `RefereeEngine` | `test_referee.py` | 15 adversarial cases + JSONL replay verified | `PASS WITH LIMITATIONS` |
| Referee (CP10) | Training (CP11) | `SimulationAdapter`, `ScoringAdapter` | `test_training.py` | 10 modules, 85 exercises, SQLite3 verified | `PASS WITH LIMITATIONS` |
| Training (CP11) | Dashboard | Python stdlib HTTP/JSON | Live `HTTPServer` probe (`/`, `/api/status`) | HTML + JSON `0.12.0-rc1` verified | `PASS WITH LIMITATIONS` |
