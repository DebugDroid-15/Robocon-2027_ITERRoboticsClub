"""Auditable referee decision records and logger."""

from dataclasses import dataclass, field
from enum import Enum
import uuid


class RefereeDecisionType(str, Enum):
    ACCEPTED = "ACCEPTED"
    REJECTED = "REJECTED"
    PENDING_EVIDENCE = "PENDING_EVIDENCE"
    NEEDS_REVIEW = "NEEDS_REVIEW"
    PROVISIONAL = "PROVISIONAL"
    INVALID = "INVALID"
    NO_ACTION = "NO_ACTION"


@dataclass(frozen=True)
class RefereeDecision:
    decision_id: str
    match_id: str
    event_id: str
    rule_id: str | None
    decision: RefereeDecisionType
    explanation: str
    evidence_considered: list[str]
    evidence_rejected: list[str]
    rule_version: str | None
    provenance: str
    timestamp_s: float
    operator_id: str | None = None


class DecisionLogger:
    """Stores chronological referee decisions."""

    def __init__(self) -> None:
        self.decisions: list[RefereeDecision] = []

    def log(
        self,
        match_id: str,
        event_id: str,
        rule_id: str | None,
        decision: RefereeDecisionType,
        explanation: str,
        evidence_considered: list[str],
        evidence_rejected: list[str],
        rule_version: str | None,
        provenance: str,
        timestamp_s: float,
        operator_id: str | None = None,
    ) -> RefereeDecision:
        rec = RefereeDecision(
            decision_id=f"dec-{uuid.uuid4().hex[:10]}",
            match_id=match_id,
            event_id=event_id,
            rule_id=rule_id,
            decision=decision,
            explanation=explanation,
            evidence_considered=list(evidence_considered),
            evidence_rejected=list(evidence_rejected),
            rule_version=rule_version,
            provenance=provenance,
            timestamp_s=timestamp_s,
            operator_id=operator_id,
        )
        self.decisions.append(rec)
        return rec
