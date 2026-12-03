# Bench 6 — TR-27 Vacuum Gripper Report

- **World:** `vacuum_gripper_bench.sdf` (`gz-sim-detachable-joint-system` synthetic attachment + `Contact` sensor + `0.220 kg` Sky target).
- **Runtime:** 500 iterations (`0.5 s` sim time, `rc=0`, `wall=3.1428 s`, `RTF=0.1591`).
- **Limitations:** Gazebo Harmonic has no native vacuum-cup suction plugin; effective seal area and leakage (`U05`) remain unresolved.
