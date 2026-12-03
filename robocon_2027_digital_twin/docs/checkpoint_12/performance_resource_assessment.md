# Checkpoint 12 — Performance & Resource Assessment

| Metric | Observed Measurement | Notes |
|---|---|---|
| Dual-robot Gazebo startup (`system.launch.py mode:=dual_robot`) | `9475 ms` | Headless `gz sim -s -r` |
| Full regression suite (`./scripts/test.sh`) | `62.01 s` | 63/63 `pytest` + source/schema checks |
| Orphaned Gazebo/bridge processes after shutdown | `0` | Verified after both probes |
| GPU acceleration | `NOT MEASURED` | Headless CPU server mode used; GPU acceleration not claimed |
| E-stop stopping distance/time in live Gazebo | `NOT MEASURED` | E-stop state latching & zero command output verified in CP7/CP9 |
