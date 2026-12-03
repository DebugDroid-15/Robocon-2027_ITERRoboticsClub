"""Structured competition event model, source categories, and evidence levels."""

from dataclasses import dataclass, field
from enum import Enum, IntEnum
import hashlib
from typing import Any


class EventSource(str, Enum):
    ROBOT_COMMAND = "ROBOT_COMMAND"
    AUTONOMY_REPORT = "AUTONOMY_REPORT"
    SENSOR_DETECTION = "SENSOR_DETECTION"
    OBJECT_TRACKER = "OBJECT_TRACKER"
    GAZEBO_PHYSICS = "GAZEBO_PHYSICS"
    REFEREE_SYSTEM = "REFEREE_SYSTEM"
    OPERATOR_INPUT = "OPERATOR_INPUT"


class EvidenceLevel(IntEnum):
    COMMAND_REPORTED = 0
    SENSOR_DETECTED = 1
    SIMULATION_PHYSICS_VERIFIED = 2
    INDEPENDENTLY_VERIFIED = 3


@dataclass
class CompetitionEvent:
    event_id: str
    match_id: str
    timestamp_s: float
    robot_id: str
    event_type: str
    source: EventSource
    evidence_level: EvidenceLevel
    object_id: str | None = None
    zone_id: str | None = None
    position_xyz_m: tuple[float, float, float] | None = None
    evidence_refs: list[str] = field(default_factory=list)
    confidence: float = 1.0
    verification_status: str = "UNVERIFIED"
    mission_id: str | None = None
    rule_eval_status: str = "PENDING"
    reporter_robot_id: str | None = None
    requested_score_delta: int | None = None
    uses_ground_truth_for_autonomy: bool = False
    payload: dict[str, Any] = field(default_factory=dict)

    @property
    def dedup_key(self) -> str:
        raw = f"{self.match_id}|{self.robot_id}|{self.event_type}|{self.object_id}|{self.zone_id}|{round(self.timestamp_s, 3)}"
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]


class EventCollector:
    """Collects chronological competition events from external ROS/sim interfaces."""

    def __init__(self) -> None:
        self.events: list[CompetitionEvent] = []

    def submit(self, event: CompetitionEvent) -> None:
        self.events.append(event)
