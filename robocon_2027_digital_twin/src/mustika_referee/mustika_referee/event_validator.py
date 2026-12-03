"""Event validation, anti-duplication, and auditable rejection logging."""

from dataclasses import dataclass
import math

from .event_collector import CompetitionEvent, EventSource
from .game_state import GameStateManager
from .match_manager import MatchManager
from .object_registry import ObjectLifecycleState


@dataclass(frozen=True)
class EventValidationResult:
    valid: bool
    reason: str
    is_duplicate: bool = False


class EventValidator:
    """Validates incoming competition events and maintains an auditable rejection log."""

    def __init__(self, max_staleness_s: float = 2.0) -> None:
        self.max_staleness_s = max_staleness_s
        self.seen_event_ids: set[str] = set()
        self.seen_dedup_keys: set[str] = set()
        self.rejection_log: list[tuple[str, str]] = []

    def _reject(self, event_id: str, reason: str, is_duplicate: bool = False) -> EventValidationResult:
        self.rejection_log.append((event_id, reason))
        return EventValidationResult(valid=False, reason=reason, is_duplicate=is_duplicate)

    def validate(
        self,
        event: CompetitionEvent,
        match: MatchManager,
        game_state: GameStateManager,
        current_sim_time_s: float,
    ) -> EventValidationResult:
        if not event.event_id:
            return self._reject("<missing>", "Missing event_id")
        if event.event_id in self.seen_event_ids or event.dedup_key in self.seen_dedup_keys:
            return self._reject(event.event_id, "Duplicate event rejected", is_duplicate=True)
        if event.match_id != match.match_id:
            return self._reject(event.event_id, f"Invalid match_id '{event.match_id}'")
        if not math.isfinite(event.timestamp_s) or event.timestamp_s < 0.0:
            return self._reject(event.event_id, "Invalid timestamp_s")
        if (current_sim_time_s - event.timestamp_s) > self.max_staleness_s:
            return self._reject(event.event_id, "Stale event rejected")
        if event.robot_id.lower() not in match.robots:
            return self._reject(event.event_id, f"Unknown robot '{event.robot_id}'")
        if event.reporter_robot_id and event.reporter_robot_id.lower() != event.robot_id.lower():
            return self._reject(event.event_id, f"Robot '{event.reporter_robot_id}' cannot emit events for '{event.robot_id}'")
        if event.source in {EventSource.ROBOT_COMMAND, EventSource.AUTONOMY_REPORT} and event.requested_score_delta is not None:
            return self._reject(event.event_id, "Robot/autonomy cannot directly modify official score")
        if event.uses_ground_truth_for_autonomy:
            return self._reject(event.event_id, "Ground truth cannot be used as operational autonomy evidence")
        if event.object_id is not None:
            if event.object_id not in game_state.objects:
                return self._reject(event.event_id, f"Unknown object_id '{event.object_id}'")
            obj = game_state.objects[event.object_id]
            expected_type = event.payload.get("object_type")
            if expected_type and expected_type != obj.object_type:
                return self._reject(event.event_id, f"Object identity mismatch: expected {obj.object_type}, got {expected_type}")
            if obj.lifecycle_state == ObjectLifecycleState.CONFLICTING:
                return self._reject(event.event_id, "Contradictory object state")
        if event.zone_id is not None and event.zone_id not in game_state.zones:
            return self._reject(event.event_id, f"Invalid zone_id '{event.zone_id}'")

        self.seen_event_ids.add(event.event_id)
        self.seen_dedup_keys.add(event.dedup_key)
        return EventValidationResult(valid=True, reason="OK")
