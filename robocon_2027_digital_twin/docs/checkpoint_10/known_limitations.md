# Checkpoint 10 — Known Limitations

1. **Missing Official Rule Sources:** Official Rulebook V1.1 PDF, Field Appendix V1.1 PDF, TEAM-BR PDF, and TEAM-RATIONALE PDF are unavailable locally; official scoring/penalties remain `DISABLED` / `UNRESOLVED` (`OFFICIAL SCORING UNAVAILABLE`).
2. **Provisional Test Ruleset:** Synthetic point/penalty values in `provisional_test_v1` are strictly for software verification and must not be reported as official RoboCon scores.
3. **Inherited CP9 & Simulation Limitations:** Live `/tr/odom` reported no measured displacement in the headless CP9 probe, live IMU/LiDAR streams were not verified, pickup/placement physics remain synthetic/provisional, and `colcon` / `gz_ros2_control` are not installed.
4. **Operator Web UI Deferred:** No web dashboard framework exists in the workspace; operator review is provided via `RefereeEngine.manual_review()` and ROS 2 topics.
5. **Physical Validation (Level C):** Not performed.
