# Blocking Inputs & Decisions Requiring Team Approval — Checkpoint 0

## A. Immediate Environment & Workspace Approvals (Required for Checkpoint 1)

1. **Workspace Directory Layout:** Confirm whether the ROS 2 workspace (`src/`, `data/`, `schemas/`, `scripts/`, `web_dashboard/`, `docs/`, `artifacts/`) should be created directly inside `c:\3D Projects\AutoRobo\` (alongside `Robocon/`) or inside `c:\3D Projects\AutoRobo\robocon_2027_digital_twin\`.
2. **WSL2 Package Installation Authorization:** Approve installing the missing ROS 2 Jazzy / build packages in WSL2 `Ubuntu-24.04`:
   - `ros-jazzy-gz-ros2-control`
   - `python3-colcon-common-extensions`
   - `python3-rosdep`
   - (Later for Phase 10/12, or via pip/venv for dashboard): `pandas`, `plotly`, `fastapi`, `uvicorn`
3. **WSLg GUI Check:** Authorize running a quick `glxinfo` / headless-vs-GUI Gazebo Harmonic probe in WSL2 to confirm whether RTX 2050 hardware acceleration works under WSLg.

## B. Mechanical & CAD Blockers (Required before Checkpoint 3 & 4)

4. **Per-Link CAD Geometry & Inertial Exports (U01):** Current `BR_cad.json` and `TR_cad.json` are `version=2` historical exports with mostly generic `Steel` material cards (106.21 kg BR, 97.01 kg TR) and no STEP/STL/DAE meshes on disk. Supply approved v3 per-link meshes (STEP/STL/DAE) and actual/measured component masses, or authorize proceeding with `physics_provisional` primitive/bounding proxies derived from `BR_cad.json` / `TR_cad.json`.
5. **BR-27 Wheel Joint Axis Discrepancy (U02):** All 4 live BR wheel joints report `(0, 0, 1)` while shaft bores are horizontal diagonals `(±0.70711, ±0.70711, 0)`. Approve deriving simulation wheel axes from the shaft bore vectors and explicitly documenting this deviation.
6. **TR-27 Mecanum Pattern Failures (U02):** Approve using simplified cylinder/anisotropic-contact proxies for TR's 152 mm A/B mecanum wheels instead of the overlapping CAD roller meshes (timeline 286/294 failures).

## C. Electrical, Actuation & Rules Blockers (Required before Checkpoint 6–9)

7. **Drive Motor & Voltage Mismatch (U03):** Reconcile `TEAM-BR` 24 V CAN RMCS-2253 description vs RMCS-225X manual (11–15 V DC step/direction). Confirm exact ordered BR & TR drive motors, drivers, gearboxes, and battery packs.
8. **Elevator, Gripper, Climb & Vacuum Specs (U04, U05):** Supply BR belt/reeving/brake specs, 16 mm cylinder-to-jaw linkage mapping, climb actuator forces/holding behavior, and TR lift drive + vacuum pump/effective cup seal area (`A_eff`) + leakage curves. Until supplied, these subsystems will run in `physics_provisional` mode and report `blocked` for rated/climb claims.
9. **Rulebook & Field Appendix Local Cache + Route Policy (U07):** Provide local copies of Official Rulebook V1.1 & Field Appendix V1.1 (and `TEAM-BR` / `TEAM-RATIONALE` PDFs if needed), and confirm whether TR's full-ramp route remains a `scenario_policy` with competition eligibility marked `blocked` pending organizer Q&A.
