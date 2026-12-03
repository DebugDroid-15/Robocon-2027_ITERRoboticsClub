# TR-27 Component Inventory & Reconciliation

| Component ID | Component Name | Source | Geometry Available | Joint Information | Confidence | Status |
|---|---|---|---|---|---|---|
| `TR_CHASSIS` | U-shaped side rails & rear deck | `TR_cad.json` / Brief A | Simplified box proxy | Fixed to `tr_base_link` | `HISTORICAL_CAD` | `PROVISIONAL_PROXY` |
| `TR_MECANUM_WHEELS` | 4× 152 mm A/B mecanum wheels | Brief B (`TR_checks.json` overlaps) | Cylindrical proxy (`r=0.076 m`) | 4× continuous (`+Y`) | `HISTORICAL_CAD` | `PROVISIONAL_PROXY` (rollers `INVALID_GEOMETRY`) |
| `TR_MAST_FIXED` | Fixed open mast | Brief A | Box proxy | Fixed to chassis | `HISTORICAL_CAD` | `PROVISIONAL_PROXY` |
| `TR_MAST_MOVING` | Moving mast | Brief A/B | Box proxy | Prismatic A (`0..0.415 m`) | `HISTORICAL_CAD` | `PROVISIONAL_PROXY` |
| `TR_CARRIAGE` | Lift carriage | Brief A/B | Box proxy | Prismatic B (`-0.352..0.040 m`) | `HISTORICAL_CAD` | `PROVISIONAL_PROXY` |
| `TR_BOOM` | Inner telescoping boom | Brief A/B | Box proxy | Prismatic C (`-0.200..0 m`) | `HISTORICAL_CAD` | `PROVISIONAL_PROXY` |
| `TR_WRIST` | Rotating roll wrist | Brief A/B | Box proxy | Revolute D (`0..pi rad`) | `HISTORICAL_CAD` | `PROVISIONAL_PROXY` |
| `TR_VACUUM_HEAD` | 4× Ø38 mm cups + 1× Ø78 mm bellows | Brief 8.4 | 5 separate cylinder proxies | Prismatic E (`-0.044..0 m`) | `HISTORICAL_CAD` | `PROVISIONAL_PROXY` |
| `TR_BALL_QUILL` | Independent ball-handling quill | Brief 8.5 | Cylinder proxy | Independent prismatic | `VISUAL_REFERENCE_ONLY` | `UNRESOLVED` |
