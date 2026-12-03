# Checkpoint 11 — ROS 2 Integration

`TrainingRosNode` (`ros_bridge.py`) publishes `/training/session_state`, `/training/exercise_state`, and `/training/evaluation`. Training remains strictly separated from CP7 safety and cannot clear E-stop or arm robots without CP7.
