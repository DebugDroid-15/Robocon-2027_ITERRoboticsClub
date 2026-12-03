# Sensor Health & Diagnostics Report

`SensorHealthMonitor` (`mustika_sensors/sensor_health.py`) tracks `INITIALIZING`, `HEALTHY`, `DEGRADED`, `STALE`, `FAILED`, and `DISCONNECTED` states, computes measured publication frequency, and raises `STOP` faults on `mustika_control.faults.FaultManager` on disconnection or invalid samples.
