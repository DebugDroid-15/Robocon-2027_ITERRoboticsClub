# BR-27 Component Inventory & Reconciliation

| Component ID | Component Name | Assembly | Source / Timeline | Geometry | Joint Info | Material / Mass / Inertia | Status |
|---|---|---|---|---|---|---|---|
| `BR_CHASSIS` | 6061-T6 pocketed chassis | `01 \| Fixed platform` | `BR_cad.json` (t=820) | Box proxy (`546x510x33 mm`) | Fixed | Card `Aluminum 6061`; physical `UNRESOLVED` | `PROVISIONAL_PROXY` |
| `BR_OMNI_WHEELS` | 4× 3-inch diagonal omni wheels | `Drive 1..4` | Brief B / `BR_cad.json` | Cylinder proxy (`76.2 mm`) | `CONFLICTING_EVIDENCE` | `UNRESOLVED` | `PROVISIONAL_PROXY` |
| `BR_GANTRY` | Belt elevator fixed gantry | `01 \| Fixed platform` | Brief A / `BR_cad.json` | Box proxy (`153x380x586 mm`) | Fixed | `UNRESOLVED` | `PROVISIONAL_PROXY` |
| `BR_MAST` | Moving cascade mast | `02 \| Moving cascade mast` | Brief B / 7.3 | Box proxy (`71x349x600 mm`) | Prismatic A (`0..0.340 m`) | `UNRESOLVED` | `PROVISIONAL_PROXY` |
| `BR_CARRIAGE` | Elevator carriage | `03 \| Elevator carriage` | Brief B / 7.3 | Box proxy (`310x340x101 mm`) | Prismatic B (`-0.018..0.445 m`) | `UNRESOLVED` | `PROVISIONAL_PROXY` |
| `BR_REACH` | Telescoping wrist reach | `03B \| Telescoping wrist` | Brief B / 7.3 | Box proxy (`290x62x62 mm`) | Prismatic C (`-0.185..0 m`) | `UNRESOLVED` | `PROVISIONAL_PROXY` |
| `BR_WRIST` | Rotating dual-range gripper | `04 \| Rotating gripper` | Brief B / 7.3 | Box proxy (`66x426x118 mm`) | Revolute D (`0..pi rad`) | `UNRESOLVED` | `PROVISIONAL_PROXY` |
| `BR_JAWS` | Independent left & right jaws | `04 \| Rotating gripper` | Brief B / 7.3 | Box proxies (`120x117x153 mm`) | Prismatic E (`0..0.110`), F (`-0.110..0`) | `UNRESOLVED` | `PROVISIONAL_PROXY` |
| `BR_FRONT_CLIMB` | Front climb frame, carriages, rollers | `Front climb` | Brief A / B | Box + cylinder proxies | 2× Prismatic (`0..0.332 m`) + 2× Continuous | `UNRESOLVED` | `PROVISIONAL_PROXY` |
| `BR_REAR_SUPPORT` | Two-stage serial rear support | `Rear support` | Brief A / B | Box proxies | 2× Serial prismatic (`0..0.175 m`) | `UNRESOLVED` | `PROVISIONAL_PROXY` |
