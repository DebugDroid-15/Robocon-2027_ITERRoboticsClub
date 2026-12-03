# Mathematics Library Architecture — Checkpoint 2

`mustika_engineering` provides a pure-Python (NumPy/SciPy) SI-unit engineering mathematics library usable both inside ROS 2 Jazzy and standalone offline.

## Module Hierarchy
- `constants.py`, `units.py`, `provenance.py`: SI constants, explicit unit conversions/validators, and Checkpoint 1 provenance integration (`CalculationResult`, `UnresolvedParameterError`).
- `mathematics/`: `vectors`, `matrices`, `rotations`, `transformations`, `coordinate_frames`, `numerical_validation`.
- `kinematics/`: `forward_kinematics`, `inverse_kinematics`, `omni_wheel`, `mecanum_wheel`, `manipulator`.
- `dynamics/`: `velocity`, `acceleration`, `force`, `torque`, `power`.
- `mechanisms/`: `belt_drive`, `pulley_system`, `elevator`, `telescopic_mechanism`, `jaw_mechanism`.
- `pneumatics/`: `pressure`, `cylinder`, `pneumatic_force`.
- `vacuum/`: `cup_force`, `gripping`, `leakage`.
- `stability/`: `centre_of_mass`, `support_polygon`, `tipping`, `climbing`.
- `robot_models/`: `br27.py` (`BR27Model`), `tr27.py` (`TR27Model`) — provenance-gated adapters reading `data/inventory/` and `data/parameters/parameter_registry.yaml`.
