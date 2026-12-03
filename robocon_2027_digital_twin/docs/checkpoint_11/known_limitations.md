# Checkpoint 11 — Known Limitations

1. **Missing Official Rulebook V1.1 & Appendices:** Practice match scoring remains `provisional_test_v1` (`OFFICIAL SCORING UNAVAILABLE`).
2. **Blocked Live Sensor Stream:** `SENS_008` (`/tr/lidar/scan`) is marked `BLOCKED` in offline/headless mode.
3. **Frontend Stack:** `web_dashboard/frontend/` has no React/Node stack installed; a zero-dependency Python stdlib HTTP/JSON backend is provided in `web_dashboard/backend/training_server.py`.
4. **Inherited CP9/CP10 Limitations:** `colcon` and `gz_ros2_control` are not installed; grasping/vacuum remain synthetic; Level C physical hardware validation is not performed.
