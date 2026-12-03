# Bench 1 & Bench 2 Reports (BR-27 Omni & TR-27 Mecanum Contact)

- **Bench 1 (`br_omni_contact_bench.sdf`):** Executed 500 iterations (`0.5 s` sim time, `rc=0`, `RTF=0.1072`). Evaluates 76.2 mm wheel fixture with `JointController` and `Contact` sensor. Wheel-axis discrepancy (`U02`) and DART isotropic `mu=0.6` limitation remain documented.
- **Bench 2 (`tr_mecanum_contact_bench.sdf`):** Executed 500 iterations (`0.5 s` sim time, `rc=0`, `RTF=0.112`). Uses simplified 152 mm cylindrical wheel proxies (excluding overlapping CAD roller meshes) and `gz-sim-mecanum-drive-system`.
