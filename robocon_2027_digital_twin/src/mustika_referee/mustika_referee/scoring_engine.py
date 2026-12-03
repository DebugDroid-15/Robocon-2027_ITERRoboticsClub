"""Idempotent, auditable scoring engine with strict official/provisional separation."""

from dataclasses import dataclass
import uuid

from .rule_provenance import RuleProvenanceClassification
from .rule_registry import RuleDefinition, RuleRegistry


@dataclass(frozen=True)
class ScoreTransaction:
    transaction_id: str
    match_id: str
    event_id: str
    rule_id: str
    rule_version: str
    score_delta: int
    previous_score: int
    updated_score: int
    verification_level: int
    provenance: str
    timestamp_s: float
    explanation: str


class ScoringEngine:
    """Maintains match score exclusively via accepted referee-authorized transactions."""

    def __init__(self, match_id: str, registry: RuleRegistry) -> None:
        self.match_id = match_id
        self.registry = registry
        self.total_score: int = 0
        self.transactions: list[ScoreTransaction] = []
        self._applied_event_ids: set[str] = set()

    @property
    def official_scoring_status(self) -> str:
        return "OFFICIAL SCORING AVAILABLE" if self.registry.has_official_scoring() else "OFFICIAL SCORING UNAVAILABLE"

    def apply_transaction(
        self,
        event_id: str,
        rule: RuleDefinition,
        verification_level: int,
        timestamp_s: float,
        score_delta: int,
        explanation: str,
    ) -> ScoreTransaction | None:
        if event_id in self._applied_event_ids:
            return None
        if not rule.enabled:
            return None
        if rule.provenance.classification == RuleProvenanceClassification.UNRESOLVED:
            return None

        prev = self.total_score
        updated = prev + score_delta
        self.total_score = updated
        self._applied_event_ids.add(event_id)
        tx = ScoreTransaction(
            transaction_id=f"tx-{uuid.uuid4().hex[:10]}",
            match_id=self.match_id,
            event_id=event_id,
            rule_id=rule.rule_id,
            rule_version=rule.rule_version,
            score_delta=score_delta,
            previous_score=prev,
            updated_score=updated,
            verification_level=verification_level,
            provenance=rule.provenance.classification.value,
            timestamp_s=timestamp_s,
            explanation=explanation,
        )
        self.transactions.append(tx)
        return tx

    def recalculate_from_transactions(self) -> int:
        return sum(tx.score_delta for tx in self.transactions)
