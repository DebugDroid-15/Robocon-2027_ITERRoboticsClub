"""Sensor health monitoring integrated with Checkpoint 7 FaultManager."""

from dataclasses import dataclass
from enum import Enum
import sys
from pathlib import Path

# Allow direct import of mustika_control if not colcon-installed
_CTRL_DIR = Path(__file__).resolve().parents[2] / "mustika_control"
if str(_CTRL_DIR) not in sys.path:
    sys.path.insert(0, str(_CTRL_DIR))

from mustika_control.faults import FaultManager, FaultSeverity


class SensorHealthState(str, Enum):
    INITIALIZING = "INITIALIZING"
    HEALTHY = "HEALTHY"
    DEGRADED = "DEGRADED"
    STALE = "STALE"
    FAILED = "FAILED"
    DISCONNECTED = "DISCONNECTED"


@dataclass
class SensorDiagnostic:
    sensor_id: str
    robot_id: str
    status: SensorHealthState
    last_timestamp_s: float | None
    measured_hz: float
    error_description: str = ""


class SensorHealthMonitor:
    """Tracks sensor message rates, delays, dropouts, and raises CP7 faults on failures."""

    def __init__(self, robot_id: str, expected_hz: dict[str, float], fault_manager: FaultManager | None = None) -> None:
        self.robot_id = robot_id
        self.expected_hz = expected_hz
        self.faults = fault_manager
        self._last_ts: dict[str, float] = {}
        self._dt_hist: dict[str, list[float]] = {k: [] for k in expected_hz}
        self._status: dict[str, SensorHealthState] = {k: SensorHealthState.INITIALIZING for k in expected_hz}

    def record_sample(self, sensor_id: str, stamp_s: float, valid: bool = True) -> SensorHealthState:
        if sensor_id not in self.expected_hz:
            raise KeyError(f"Unknown sensor_id: {sensor_id}")
        if not valid:
            self._status[sensor_id] = SensorHealthState.FAILED
            if self.faults:
                self.faults.raise_fault("SENSOR_FAILURE", FaultSeverity.STOP, stamp_s, f"{sensor_id} invalid sample")
            return self._status[sensor_id]

        prev = self._last_ts.get(sensor_id)
        if prev is not None and stamp_s > prev:
            self._dt_hist[sensor_id].append(stamp_s - prev)
            self._dt_hist[sensor_id] = self._dt_hist[sensor_id][-20:]
        self._last_ts[sensor_id] = stamp_s
        self._status[sensor_id] = SensorHealthState.HEALTHY
        return SensorHealthState.HEALTHY

    def evaluate(self, now_s: float, stale_threshold_s: float = 0.5, disconnect_threshold_s: float = 2.0) -> dict[str, SensorDiagnostic]:
        diags: dict[str, SensorDiagnostic] = {}
        for sid, exp_hz in self.expected_hz.items():
            last = self._last_ts.get(sid)
            hist = self._dt_hist.get(sid, [])
            meas_hz = (len(hist) / sum(hist)) if hist and sum(hist) > 0 else 0.0
            if last is None:
                st = SensorHealthState.INITIALIZING
                err = "no samples received yet"
            elif (now_s - last) > disconnect_threshold_s:
                st = SensorHealthState.DISCONNECTED
                err = f"disconnected ({now_s - last:.2f}s since last sample)"
                if self.faults:
                    self.faults.raise_fault("SENSOR_DISCONNECTED", FaultSeverity.STOP, now_s, f"{sid}: {err}")
            elif (now_s - last) > stale_threshold_s:
                st = SensorHealthState.STALE
                err = f"stale ({now_s - last:.2f}s delay)"
            elif meas_hz > 0 and meas_hz < 0.5 * exp_hz:
                st = SensorHealthState.DEGRADED
                err = f"low rate {meas_hz:.1f}Hz < {exp_hz:.1f}Hz"
            else:
                st = self._status[sid]
                err = ""
            self._status[sid] = st
            diags[sid] = SensorDiagnostic(sid, self.robot_id, st, last, meas_hz, err)
        return diags
