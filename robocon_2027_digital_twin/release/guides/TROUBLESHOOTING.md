# Troubleshooting

- **`colcon: command not found`:** Expected in this environment; run `./scripts/test.sh` and `ros2 launch src/...` directly by path.
- **Orphaned Gazebo processes:** Run `pkill -f "gz sim"; pkill -f "parameter_bridge"`.
- **Official scoring unavailable:** Expected until Official Rulebook V1.1 PDF is supplied.
