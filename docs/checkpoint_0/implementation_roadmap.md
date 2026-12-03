# Implementation Roadmap — ROBOCON 2027 Digital Twin

Following Section 22 & E9 of the master specification, implementation proceeds strictly by checkpoint with review gates:

| Checkpoint | Phase / Scope | Key Deliverables | Gate / Verification |
|---|---|---|---|
| **0 (Current)** | Environment & Source Audit | `environment_audit.md`, `source_manifest.yaml`, `source_reconciliation.csv`, `dependency_compatibility.md`, `implementation_roadmap.md`, `blocking_inputs.md` | **STOP & REVIEW** — Team approves workspace path, missing apt installs, and provisional/axis decisions |
| **1** | Workspace, Schemas & CI Skeleton | `src/mustika_interfaces`, JSON schemas (`parameter`, `scenario`, `batch_result`), `data/inventory/*`, `scripts/{doctor,build,test}.sh`, minimal 1-joint `/clock` fixture | `colcon build` + schema validation + `/clock` bridge probe pass |
| **2** | Engineering Math Library | `src/mustika_engineering` (units, provenance, frames, inertia aggregation, omni/mecanum Jacobians, belt/pneumatic/vacuum/stability/energetics) | `pytest` unit tests against closed-form analytical fixtures (`1e-8` on float64 fixtures) |
| **3** | TR-27 Digital Twin | `src/mustika_tr_description`, `tr_link_manifest.yaml`, Xacro/URDF, simplified collision proxies, drive bench | CAD zero/limit pose check, inertia tensor checks, mecanum drive bench |
| **4** | BR-27 Digital Twin | `src/mustika_br_description`, `br_link_manifest.yaml`, Xacro/URDF, resolved/provisional wheel axes, drive bench | CAD zero/limit pose check, inertia tensor checks, diagonal omni drive bench |
| **5** | Arena & Game Objects | `src/mustika_arena`, `field_dimensions.yaml`, SDF world generator, Earth/Sky/Mustika objects | Dimension ledger audit, red/blue symmetry, footprint/boundary checks |
| **6** | Physics Systems | `src/mustika_gz_systems` (traction, fluid, grasp, contact observer), ramp braking, lift/jaw/vacuum/climb benches | Passivity, slip, hold/drop on power loss, high-lift/climb interlock |
| **7** | ROS 2 Control & Safety | `src/mustika_control` (`/br/*`, `/tr/*` namespaces, arbiters, odometry, watchdogs, e-stop, fault latch) | Namespace isolation, single `/clock`, unique TF authority, stale-cmd rejection |
| **8** | Autonomous Missions | `src/mustika_autonomy` (independent BR & TR state machines, local perception contracts, teleop training mode) | No shared global truth in competition mode, recovery & timeout tests |
| **9** | Competition Referee | `src/mustika_referee` (deterministic rule engine, Sanctuary Mandate, Mustika handoff, 180s cutoff, route policy gate) | Rule-cited event tests, negative cases, unresolved route eligibility block |
| **10** | Dual-Robot Integration | `src/mustika_bringup`, `src/mustika_scenarios`, acceptance fixtures (`dual_handoff_without_truth`, `sanctuary_then_mustika`, etc.) | Seeded headless integration runs + topic/graph isolation tests |
| **11** | Engineering Dashboard | `web_dashboard/{frontend,backend,shared_schemas}` (React/TS/R3F 3D viewport, read-only telemetry, training controls) | Read-only observer isolation, unit/evidence badges on all charts |
| **12** | Analytics, Replay & Reports | `src/mustika_viz` (MCAP recording, `events.jsonl`, `metrics.csv`, HTML/plot reports, replay scrubber) | Re-export from recorded run without rerunning physics |
| **13** | System Validation & QA | `tests/{acceptance,regression}`, performance & RTF benchmarks | Full regression suite passes with documented limitations |
| **14** | Release Candidate | Complete docs, `devcontainer`, fresh-checkout smoke test, demonstration MP4s | Clean build + reproducible seeded run from fresh checkout |
