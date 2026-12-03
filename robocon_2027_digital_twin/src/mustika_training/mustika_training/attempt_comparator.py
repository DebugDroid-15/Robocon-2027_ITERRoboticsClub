"""Compares compatible exercise attempts across sessions."""

from dataclasses import dataclass
from .session_manager import TrainingSession


class IncompatibleComparisonError(ValueError):
    """Raised when comparing attempts from different exercises."""


@dataclass(frozen=True)
class AttemptComparison:
    exercise_id: str
    attempt_a: int
    attempt_b: int
    deltas: dict[str, float]


class AttemptComparator:
    """Compares numeric telemetry between two attempts of the same exercise."""

    def compare(self, sess_a: TrainingSession, sess_b: TrainingSession) -> AttemptComparison:
        if sess_a.exercise_id != sess_b.exercise_id:
            raise IncompatibleComparisonError(
                f"Cannot compare different exercises: {sess_a.exercise_id} vs {sess_b.exercise_id}"
            )
        deltas: dict[str, float] = {}
        for k, va in sess_a.metrics.items():
            vb = sess_b.metrics.get(k)
            if isinstance(va, (int, float)) and not isinstance(va, bool) and isinstance(vb, (int, float)) and not isinstance(vb, bool):
                deltas[k] = float(vb) - float(va)
        return AttemptComparison(
            exercise_id=sess_a.exercise_id,
            attempt_a=sess_a.attempt_number,
            attempt_b=sess_b.attempt_number,
            deltas=deltas,
        )
