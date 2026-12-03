# TR-27 Control Design

- **Adapter:** `TR27ControlAdapter` (`/tr` namespace).
- **Interlocks:** Joint limits from `tr27_joints.yaml`, and conservative exclusion forbidding simultaneous vacuum activation while `tr_ball_quill_joint > 0.02 m`.
- **Live Gazebo Bridge:** Tested in `control_test_world.sdf` with `gz-sim-mecanum-drive-system`, `gz-sim-odometry-publisher-system` (`/tr/odom`), and `gz-sim-joint-state-publisher-system` (`/tr/joint_states`).
- **Limitations:** DART isotropic friction does not reproduce true mecanum roller slip; vacuum attachment remains synthetic.
