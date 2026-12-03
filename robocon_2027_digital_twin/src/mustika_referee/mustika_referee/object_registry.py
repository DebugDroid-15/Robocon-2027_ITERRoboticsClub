"""Game-object registry and lifecycle states integrated with CP5 mustika_arena."""

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
import yaml


class ObjectLifecycleState(str, Enum):
    AVAILABLE = "AVAILABLE"
    DETECTED = "DETECTED"
    APPROACHED = "APPROACHED"
    INTERACTION_ATTEMPTED = "INTERACTION_ATTEMPTED"
    INTERACTION_VERIFIED = "INTERACTION_VERIFIED"
    TRANSPORTED = "TRANSPORTED"
    PLACEMENT_ATTEMPTED = "PLACEMENT_ATTEMPTED"
    PLACEMENT_VERIFIED = "PLACEMENT_VERIFIED"
    LOST = "LOST"
    UNKNOWN = "UNKNOWN"
    DAMAGED = "DAMAGED"
    INVALID = "INVALID"
    CONFLICTING = "CONFLICTING"
    RELEASED = "RELEASED"


@dataclass
class TrackedObject:
    object_id: str
    object_type: str
    lifecycle_state: ObjectLifecycleState = ObjectLifecycleState.AVAILABLE
    robot_reported_state: str = "AVAILABLE"
    verified_zone: str | None = None
    last_position_xyz_m: tuple[float, float, float] | None = None
    assigned_robot: str | None = None
    last_observed_s: float = 0.0
    history: list[tuple[float, str, str]] = field(default_factory=list)


def load_cp5_object_types() -> set[str]:
    cfg_path = Path(__file__).resolve().parents[2] / "mustika_arena" / "config" / "game_object_registry.yaml"
    data = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
    return set(data.get("objects", {}).keys())


def load_cp5_zones() -> dict[str, dict]:
    cfg_path = Path(__file__).resolve().parents[2] / "mustika_arena" / "config" / "arena_zones.yaml"
    data = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
    return {z["zone_id"]: z for z in data.get("zones", [])}
