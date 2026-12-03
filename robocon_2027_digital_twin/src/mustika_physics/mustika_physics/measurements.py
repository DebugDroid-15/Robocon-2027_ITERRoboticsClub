"""Structured measurement records for Checkpoint 6 physics experiments."""

from dataclasses import dataclass, asdict
from typing import Any


@dataclass
class BenchMeasurement:
    sim_time_s: float
    entity_name: str
    position_xyz_m: tuple[float, float, float]
    linear_velocity_xyz_m_s: tuple[float, float, float]
    contact_detected: bool
    notes: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
