"""Fault detection, severity classification, and latching (Checkpoint 7)."""

from dataclasses import dataclass
from enum import Enum


class FaultSeverity(str, Enum):
    WARNING = "WARNING"
    STOP = "STOP"
    CRITICAL = "CRITICAL"


@dataclass
class FaultRecord:
    fault_id: str
    robot_id: str
    category: str
    severity: FaultSeverity
    timestamp_s: float
    description: str
    active: bool = True
    latched: bool = True


class FaultManager:
    """Per-robot fault latching and precondition-gated recovery."""

    def __init__(self, robot_id: str) -> None:
        self.robot_id = robot_id
        self._seq = 0
        self.faults: dict[str, FaultRecord] = {}

    def raise_fault(
        self,
        category: str,
        severity: FaultSeverity,
        timestamp_s: float,
        description: str,
    ) -> FaultRecord:
        self._seq += 1
        fid = f"{self.robot_id}_fault_{self._seq:04d}"
        rec = FaultRecord(
            fault_id=fid,
            robot_id=self.robot_id,
            category=category,
            severity=severity,
            timestamp_s=timestamp_s,
            description=description,
            active=True,
            latched=(severity in (FaultSeverity.STOP, FaultSeverity.CRITICAL)),
        )
        self.faults[fid] = rec
        return rec

    def has_blocking_fault(self) -> bool:
        return any(f.active and f.severity in (FaultSeverity.STOP, FaultSeverity.CRITICAL) for f in self.faults.values())

    def has_critical_fault(self) -> bool:
        return any(f.active and f.severity == FaultSeverity.CRITICAL for f in self.faults.values())

    def clear_faults(self, allow_critical: bool = False) -> tuple[bool, str]:
        if self.has_critical_fault() and not allow_critical:
            return False, "critical fault active; explicit critical reset authorization required"
        for f in self.faults.values():
            f.active = False
        return True, "faults cleared"
