# Known Physics Limitations — Checkpoint 6

1. **All 8 benches are `TIER 1 — SYNTHETIC FIXTURE`:** Physical masses (`U01`), motor maps (`U03`), floor/pad friction (`U03/U08`), BR belt/jaw/climb specs (`U04`), and TR vacuum seal/pump curves (`U05`) remain unresolved.
2. **DART Anisotropic Friction:** `dartsim` does not natively guarantee ODE-style `mu2` omni/mecanum roller slip.
3. **Vacuum Gripper:** Uses `DetachableJoint` synthetic fixture rather than fluid-coupled suction physics.
4. **Custom C++ Plugins & `gz_ros2_control`:** Blocked by missing `colcon` and `ros-jazzy-gz-ros2-control`.
