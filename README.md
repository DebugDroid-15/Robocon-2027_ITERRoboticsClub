# ITER Robotics Club,
## Robocon Submission 2027

**Faculty-Review Engineering & Digital-Twin Submission — Original MUSTIKA BR-27 (Builder) & TR-27 (Transporter)**  
*Status: `PASS WITH LIMITATIONS` (Software & Simulation) | Physical Validation: `NOT PERFORMED` | Submission Readiness: `PREPARED FOR FACULTY REVIEW (NOT SUBMITTED)`*

---

## 1. Quick Navigation

| Track | Entry Point | Purpose |
|---|---|---|
| **Faculty Reviewers** | [FACULTY_REVIEW_SUMMARY.md](submission/faculty_review/FACULTY_REVIEW_SUMMARY.md) | Executive review scope, design gates, and exclusions |
| **Validation Ledger** | [VALIDATION_STATUS.md](docs/VALIDATION_STATUS.md) & [validation_matrix.csv](docs/validation_matrix.csv) | Independent evidence table (`source present` / `static parse` / `runtime` / `blocked` / `physical`) |
| **Engineering Library (Read-Only)** | [START_HERE.txt](MUSTIKA_Original_Robots_Engineering_Library/START_HERE.txt) | 15 PDF volumes (max 24 pp), 491 images, 4 kinematic MP4s, R00 CAD data |
| **Searchable Part Finder** | [part_finder_index.md](docs/part_finder_index.md) | Verified index of all **463** parts (`340` BR + `123` TR) linked to PDFs & images |
| **Electronics & Pi Shield** | [pcb_interface_matrix.md](docs/pcb_interface_matrix.md) & [README_Presentation.txt](MUSTIKA_Original_Robots_Engineering_Library/PCB/README_Presentation.txt) | P0 `MUSTIKA_H7_Pi_Shield` KiCad files, pinout & simulation-to-hardware contract |
| **ROS 2 / Gazebo Digital Twin** | [robocon_2027_digital_twin/](robocon_2027_digital_twin/) | 13-package ROS 2 Jazzy + Gazebo Harmonic workspace (`0.12.0-rc1`) |
| **Asset Integrity & Rights** | [asset-manifest.csv](docs/asset-manifest.csv) & [EXCLUSIONS_AND_RIGHTS.md](submission/supporting/EXCLUSIONS_AND_RIGHTS.md) | 538-file SHA-256 manifest, third-party references & upload exclusions |

---

## 2. Original Robots — Mechanical & CAD Architecture

| MUSTIKA BR-27 (Isometric 3D Export) | MUSTIKA TR-27 (Isometric 3D Export) |
|---|---|
| ![BR-27 Isometric](MUSTIKA_Original_Robots_Engineering_Library/Images/BR/01_Assembly_Views/BR_iso.jpg) | ![TR-27 Isometric](MUSTIKA_Original_Robots_Engineering_Library/Images/TR/01_Assembly_Views/TR_iso.jpg) |
| ![BR-27 Exploded](MUSTIKA_Original_Robots_Engineering_Library/Images/BR/01_Assembly_Views/BR_explode.jpg) | ![TR-27 Exploded](MUSTIKA_Original_Robots_Engineering_Library/Images/TR/01_Assembly_Views/TR_explode.jpg) |
| ![BR-27 Numbered Map](MUSTIKA_Original_Robots_Engineering_Library/Images/BR/01_Assembly_Views/BR_numbered_map.png) | ![TR-27 Numbered Map](MUSTIKA_Original_Robots_Engineering_Library/Images/TR/01_Assembly_Views/TR_numbered_map.png) |

The submission covers the two original MUSTIKA 2027 competition robots without redesigning legacy mechanics:

| Subsystem | MUSTIKA BR-27 (Builder Robot) | MUSTIKA TR-27 (Transporter Robot) |
|---|---|---|
| **Drivetrain** | 4-wheel diagonal omni (`76.2 mm` wheels) | 4-wheel mecanum (`152 mm` wheels) |
| **Primary Lift / Reach** | Cascade elevator + horizontal slide | Telescoping mast + carriage + boom |
| **End Effector** | Roll wrist + rolling parallel-jaw head | Vacuum cup array + separate Mustika ball quill |
| **Terrain / Climbing** | Staged front/rear climb supports | Full-ramp ground-to-L1 traversal |
| **Catalogue Parts** | **340** parts (`BR-001`..`BR-340`) | **123** parts (`TR-001`..`TR-123`) |
| **CAD Caveats** | `1490.69 mm` sampled combined pose; wheel-bore axis discrepancy (`U02`); nominal material-card masses only | Unresolved roller-carrier warnings; nominal material-card masses only |

> **Important Evidence Distinction:** All 4 MP4 videos in `MUSTIKA_Original_Robots_Engineering_Library/Videos/` (`All_Ramp_Deliveries_Victory_Spins.mp4`, `Match_Sequence.mp4`, `TR_Ramp_BR_Stairs.mp4`, `Joint_Demonstration.mp4`) are **kinematic presentation sequences** (with victory spins classified as presentation), not autonomous navigation, contact-dynamics, or loaded-climb proofs. `Analytical_Not_FEA` contains analytical beam/load plots only—no solved FEA or physical strain dataset is claimed.

---

## 3. Local Electronics — MUSTIKA H7 Pi Shield (P0 Presentation Only)

![MUSTIKA H7 Pi Shield 3D Render](MUSTIKA_Original_Robots_Engineering_Library/PCB/Review/MUSTIKA_H7_Shield_3D.png)

- **Scope:** One `65 × 56 mm` Pi-format shield per robot (never interconnect BR and TR boards), built around `STM32H743VIT6`, `AP2112K-3.3` local LDO, `3.3 V` Raspberry Pi UART, `TCAN332DR` local classic CAN (`1 Mbit/s`, `120 Ω` end jumper), 4 logic PWM/direction channels, 4 encoder A/B pairs, lift/wrist step/direction, tool request, and `STOP_OK` / home / start / freeze monitor inputs.
- **Native Review Findings (Disclosed Openly):**
  - `connectivity.xml` reports **25 unconnected items**.
  - Full ERC/DRC did **not** complete within attempted time budgets.
  - **No firmware** and **no physical/powered tests** are supplied.
  - `STOP_OK` is a monitor input only; external hardwired E-stop and gravity retention remain mandatory.
  - Full pinout contract: [pcb_interface_matrix.md](docs/pcb_interface_matrix.md).

---

## 4. ROS 2 Jazzy & Gazebo Harmonic Digital Twin (`robocon_2027_digital_twin/`)

![Gazebo Harmonic Arena with BR-27 and TR-27](robocon_2027_digital_twin/artifacts/screenshots/robocon_2027_arena_with_bots.png)

### Workspace Packages (13)
`mustika_interfaces`, `mustika_engineering`, `mustika_tr_description`, `mustika_br_description`, `mustika_arena`, `mustika_physics`, `mustika_control`, `mustika_sensors`, `mustika_autonomy`, `mustika_referee`, `mustika_training`, `mustika_bringup`, `mustika_scenarios` (plus `web_dashboard/`).

### Tested Commands (Ubuntu 24.04 / ROS 2 Jazzy / Gazebo Harmonic)
```bash
cd robocon_2027_digital_twin
source /opt/ros/jazzy/setup.bash

# 1. Schema & unit/integration regression (63/63 pytest passing)
python3 scripts/validate_schemas.py
pytest -v

# 2. Full verification script (source integrity + schemas + pytest + colcon test if available)
./scripts/test.sh

# 3. Headless Gazebo Harmonic unified bringup modes
ros2 launch src/mustika_bringup/launch/system.launch.py mode:=arena
ros2 launch src/mustika_bringup/launch/system.launch.py mode:=br_only
ros2 launch src/mustika_bringup/launch/system.launch.py mode:=tr_only
ros2 launch src/mustika_bringup/launch/system.launch.py mode:=dual_robot
ros2 launch src/mustika_bringup/launch/system.launch.py mode:=practice_match

# 4. Live TR-27 Gazebo control & odometry displacement fixture
ros2 launch src/mustika_control/launch/control_test.launch.py
```

---

## 5. Known Limitations & Unresolved Gates

1. **Missing Authoritative Competition Rules:** Official ABU Robocon 2027 Rulebook V1.1 PDF, Field Appendix V1.1 PDF, TEAM-BR PDF, and TEAM-RATIONALE PDF are unavailable locally; official competition scoring and penalties remain `DISABLED` (`OFFICIAL SCORING UNAVAILABLE`).
2. **Provisional Simulation Parameters:** BR-27 wheel-axis orientation (`U02`), motor/actuator torque curves, anisotropic mecanum/omni DART friction, and TR-27 vacuum gripping remain provisional/synthetic.
3. **Unverified Live Streams & Metrics:** Live `/tr/imu/data` and `/tr/lidar/scan` streams, live BR-27 Gazebo displacement, live closed-loop autonomous navigation in Gazebo, and physical E-stop stopping distance remain `NOT VERIFIED` / `NOT MEASURED`.
4. **Electronics & Physical Validation:** `MUSTIKA_H7_Pi_Shield` is P0 presentation only (25 unconnected items, incomplete ERC/DRC, no firmware); **Level C physical hardware validation is `NOT PERFORMED`**.
5. **WSL2 vs Codespace Dependencies:** `colcon` and `ros-jazzy-gz-ros2-control` are absent in the local WSL2 environment (`BLOCKED` there); in the GitHub Codespace, `colcon` is available and `mustika_engineering`/`mustika_control`/`mustika_sensors`/`mustika_autonomy` pass `colcon test`, while `mustika_referee`/`mustika_training` need `pytest` runner config for `colcon test` and `ament_xmllint` requires network schema access.
