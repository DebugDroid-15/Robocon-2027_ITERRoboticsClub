# BR-27 Kinematics, Visualization, Physics Readiness & Provenance

- **Kinematics Integration (`br27_kinematics_integration.md`):** `br27_geometry.yaml` (`layout_radius_m=0.280`, `radius_m=0.0381`) integrates with `OmniDriveKinematics.synthetic_symmetric_diagonal()` for mathematical validation; physical BR-27 wheel axes remain `CONFLICTING_EVIDENCE`.
- **Visualization (`br27_visualization_report.md`):** `launch/display.launch.py` + `rviz/br27.rviz` (`br_base_link`, `/br/robot_description`).
- **Physics Readiness (`br27_physics_readiness.md`):** Visual-only & kinematic demo **READY**; physics-provisional & calibrated candidate **BLOCKED** (inertials `UNRESOLVED`, `gz_ros2_control` & anisotropic contact plugin pending).
- **Provenance (`br27_provenance_report.md`):** `br27_provenance.yaml` & `parameter_registry.yaml` keep `BR_PHYSICAL_MASS_KG=null` (`106.2083 kg` CAD Steel-card diagnostic only) and RMCS-2253 24V vs RMCS-225X 11–15V mismatch unresolved.
