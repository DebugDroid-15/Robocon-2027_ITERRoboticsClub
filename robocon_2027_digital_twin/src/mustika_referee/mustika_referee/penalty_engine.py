"""Configurable penalty and violation evaluation engine."""

from dataclasses import dataclass

from .event_collector import CompetitionEvent
from .rule_registry import RuleDefinition


@dataclass(frozen=True)
class PenaltyRecord:
    event_id: str
    robot_id: str
    rule_id: str
    severity: str
    score_delta: int
    match_state_effect: str
    robot_state_effect: str
    provenance: str
    timestamp_s: float


class PenaltyEngine:
    """Evaluates boundary, restricted-zone, and safety violations against active penalty rules."""

    def __init__(self) -> None:
        self.records: list[PenaltyRecord] = []

    def evaluate(self, event: CompetitionEvent, rule: RuleDefinition) -> PenaltyRecord | None:
        if not rule.enabled:
            return None
        rec = PenaltyRecord(
            event_id=event.event_id,
            robot_id=event.robot_id,
            rule_id=rule.rule_id,
            severity=rule.severity,
            score_delta=int(rule.penalty_delta or 0),
            match_state_effect=rule.match_state_effect,
            robot_state_effect=rule.robot_state_effect,
            provenance=rule.provenance.classification.value,
            timestamp_s=event.timestamp_s,
        )
        self.records.append(rec)
        return rec
