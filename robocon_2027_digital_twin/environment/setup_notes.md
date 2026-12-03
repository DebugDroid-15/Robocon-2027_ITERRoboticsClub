# Environment Setup Notes

## WSL2 Path Mapping
- Windows authoritative source workspace: `C:\3D Projects\AutoRobo\robocon_2027_digital_twin`
- WSL2 mount path: `/mnt/c/3D Projects/AutoRobo/robocon_2027_digital_twin`
- Original immutable reference assets: `C:\3D Projects\AutoRobo\Robocon` (`/mnt/c/3D Projects/AutoRobo/Robocon`)

## Colcon Build Performance Note
For large C++ builds (`mustika_gz_systems`, `mustika_interfaces`), `colcon build` can target a Linux-native build/install/log directory (e.g. `~/robocon_2027_ws/{build,install,log}`) via `--build-base` / `--install-base` / `--log-base` while keeping `src/` in `/mnt/c/3D Projects/AutoRobo/robocon_2027_digital_twin/src`.

## Missing System Packages (Require Team Authorization)
```bash
sudo apt-get update && sudo apt-get install -y \
  python3-colcon-common-extensions \
  python3-rosdep \
  ros-jazzy-gz-ros2-control
```
