# Build Instructions (WSL2 Ubuntu 24.04)

## 1. Install Missing Build Dependencies (Once Authorized)
```bash
sudo apt-get update && sudo apt-get install -y \
  python3-colcon-common-extensions \
  python3-rosdep \
  ros-jazzy-gz-ros2-control
```

## 2. Verify Environment & Build
```bash
cd "/mnt/c/3D Projects/AutoRobo/robocon_2027_digital_twin"
./scripts/doctor.sh
./scripts/build.sh
```

## 3. Run Validation & Tests
```bash
./scripts/test.sh
```

## 4. Run Minimal Gazebo `/clock` Probe
```bash
source /opt/ros/jazzy/setup.bash
ros2 launch src/mustika_bringup/launch/checkpoint_1_probe.launch.py
```
