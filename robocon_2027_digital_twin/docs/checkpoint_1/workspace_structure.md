# Workspace Structure — Checkpoint 1

**Approved Root:** `C:\3D Projects\AutoRobo\robocon_2027_digital_twin`  
**Immutable Reference Assets:** `C:\3D Projects\AutoRobo\Robocon`

## Directory Map

| Directory | Purpose | Checkpoint 1 Status |
|---|---|---|
| `docs/checkpoint_0/` | Immutable copy of Checkpoint 0 audit deliverables | Populated |
| `docs/checkpoint_1/` | Checkpoint 1 foundation & validation documentation | Populated |
| `docs/{architecture,engineering,validation}/` | Future phase technical documentation | Created |
| `data/inventory/{br,tr}/` | Robot & component registries (`robot_inventory.yaml`, `component_registry.yaml`) | Populated |
| `data/parameters/` | Master `parameter_registry.yaml` | Populated |
| `data/{scenarios,provenance}/` | Scenario configs and provenance logs | Created |
| `schemas/` | JSON Schema Draft 2020-12 definitions (`common`, `parameter`, `scenario`, `batch_result`) | Populated & Validated |
| `src/mustika_interfaces/` | ROS 2 `.msg`, `.srv`, `.action` definitions | Implemented (awaiting `colcon` build) |
| `src/mustika_engineering/` | Pure-Python SI engineering & provenance library | Foundation implemented & tested |
| `src/mustika_bringup/` | Minimal Gazebo Harmonic `/clock` probe & launch config | Implemented & `/clock` verified |
| `src/mustika_scenarios/` | Scenario orchestration package metadata | Scaffolded |
| `src/mustika_{br_description,tr_description,arena,gz_systems,control,autonomy,referee,viz}/` | Future-phase packages (documented placeholders only) | Scaffolded |
| `tests/{unit,integration,acceptance,fixtures}/` | Automated test suites & schema fixtures | Populated & Validated |
| `scripts/` | `doctor.sh`, `build.sh`, `test.sh`, `validate_schemas.py`, `verify_sources.py` | Implemented & Executed |
| `environment/` | `dependency_manifest.yaml`, `setup_notes.md` | Populated |
| `web_dashboard/`, `artifacts/`, `ci/` | Dashboard, ignored run outputs, CI notes | Created |
