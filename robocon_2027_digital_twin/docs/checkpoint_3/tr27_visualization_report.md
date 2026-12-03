# TR-27 Visualization Report

- **Launch File:** `src/mustika_tr_description/launch/display.launch.py` (`robot_state_publisher` under `/tr`, `joint_state_publisher_gui`, `rviz2 -d rviz/tr27.rviz`).
- **RViz2 Config:** Dark engineering viewport, fixed frame `tr_base_link`, `RobotModel` on `/tr/robot_description`, `TF` axes, and `0.25 m` grid.
- **Note:** Automated headless verification expanded Xacro and validated all 17 links and 16 joints via `pytest`; interactive GUI rendering requires running `display.launch.py` in WSLg.
