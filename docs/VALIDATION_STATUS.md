# Validation Status Ledger — MUSTIKA ROBOCON 2027

**Repository Root:** `C:\3D Projects\AutoRobo`  
**Digital Twin Release:** `0.12.0-rc1`  
**Audit Date:** `2026-12-03`

## Classification Key
- `source present` — Immutable file/asset verified on disk and SHA-256 hashed.
- `static parse checked` — Validated against JSON Schema / YAML / XML / CSV / URDF-Xacro parser.
- `runtime reproduced` — Executed and observed directly in Python / ROS 2 Jazzy / Gazebo Harmonic.
- `blocked` — Cannot run due to missing local dependency or missing official document.
- `physical evidence supplied` — Real hardware measurement (`NONE` / `NOT PERFORMED` in this submission).

## Evidence Summary

| Capability / Area | Classification | Command / Method | Environment | Exit / Result | Evidence Path |
|---|---|---|---|---|---|
| Engineering Library (538 files, 15 PDFs, 463 parts, 491 images, 4 MP4s) | `source present` + `static parse checked` | Python SHA-256 + `Part_Finder.csv` / `Volume_Guide.csv` check | WSL2 Ubuntu 24.04 | `0` (`MISSING_IMGS=0`) | [asset-manifest.csv](asset-manifest.csv), [part_finder_index.md](part_finder_index.md) |
| PCB Pinout & Connectivity Audit (`MUSTIKA_H7_Pi_Shield`) | `source present` + `static parse checked` | `Connector_Pinout.csv` + `README_Presentation.txt` | Static audit | P0 only; 25 unconnected items | [pcb_interface_matrix.md](pcb_interface_matrix.md) |
| JSON Schemas & `parameter_registry.yaml` | `static parse checked` | `python3 scripts/validate_schemas.py` | WSL2 & Codespace | `0` (all valid) | [robocon_2027_digital_twin/scripts/validate_schemas.py](../robocon_2027_digital_twin/scripts/validate_schemas.py) |
| Python Unit & Integration Suite (13 packages) | `runtime reproduced` | `pytest -v` / `./scripts/test.sh` | WSL2 & Codespace | `0` (**63/63** passed) | [validation_matrix.csv](validation_matrix.csv) |
| Dual-Robot Gazebo Harmonic Arena & URDF Spawning | `runtime reproduced` | `arena.launch.py gui:=true` + `spawn_br27` + `spawn_tr27` | WSL2 + Gazebo Harmonic | `0` (both robots + objects rendered) | [robocon_2027_arena_with_bots.png](../robocon_2027_digital_twin/artifacts/screenshots/robocon_2027_arena_with_bots.png) |
| Live TR-27 Gazebo Control & Odometry Fixture | `runtime reproduced` | `control_test.launch.py` + `/tr/gz/cmd_vel` | WSL2 + ROS 2 Jazzy | `0` (`DELTA_X=-0.8390 m`, 21 odom, 20 js) | [live_robotics_verification.md](post_release_audit/live_robotics_verification.md) |
| Official Competition Scoring (Rulebook V1.1) | `blocked` | Rule source audit | Local workspace | Official PDFs missing (`OFFICIAL SCORING UNAVAILABLE`) | [rule_source_audit.md](../robocon_2027_digital_twin/docs/checkpoint_10/rule_source_audit.md) |
| `colcon` / `gz_ros2_control` Build in WSL2 | `blocked` | `bash scripts/doctor.sh` | WSL2 Ubuntu 24.04 | `1` (5 deps missing) | [release_inventory.md](post_release_audit/release_inventory.md) |
| Physical Robot / PCB / Hardware Validation | `physical evidence supplied` -> **NOT PERFORMED** | N/A | N/A | `NOT PERFORMED` | [known_limitations.md](../robocon_2027_digital_twin/docs/checkpoint_12/known_limitations.md) |
