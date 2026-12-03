# Safety Interlocks Reference

- **BR-27 (`check_br27_interlocks`):** Enforces all 10 joint limits, requires `climb_authorized=True` for climb joints, and blocks `br_mast_joint > 0.15 m` during climb deployment.
- **TR-27 (`check_tr27_interlocks`):** Enforces all 6 joint limits and blocks vacuum activation while `tr_ball_quill_joint > 0.02 m`.
