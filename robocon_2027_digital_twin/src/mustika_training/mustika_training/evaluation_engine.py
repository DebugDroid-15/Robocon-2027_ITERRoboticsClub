"""Deterministic exercise evaluation engine."""

from dataclasses import dataclass
from enum import Enum
from typing import Any

from .exercise_manager import ExerciseDefinition
from .session_manager import SessionState, TrainingSession


class EvaluationStatus(str, Enum):
    PASSED = "PASSED"
    PASSED_WITH_LIMITATIONS = "PASSED_WITH_LIMITATIONS"
    FAILED = "FAILED"
    BLOCKED = "BLOCKED"
    NOT_EVALUATED = "NOT_EVALUATED"


@dataclass(frozen=True)
class EvaluationResult:
    exercise_id: str
    status: EvaluationStatus
    measured: dict[str, Any]
    failed_criteria: list[str]
    suggestions: list[str]
    evidence_level: str


class EvaluationEngine:
    """Evaluates exercise outcomes against criteria; blocked/incomplete sessions never pass."""

    def evaluate(self, ex: ExerciseDefinition, session: TrainingSession) -> EvaluationResult:
        if session.state == SessionState.BLOCKED or session.metrics.get("status") == "BLOCKED":
            return EvaluationResult(
                ex.exercise_id,
                EvaluationStatus.BLOCKED,
                dict(session.metrics),
                ["Simulation or sensor stream blocked"],
                ["Verify live stream availability or use offline dataset"],
                "BLOCKED",
            )
        if not session.metrics or session.state in {SessionState.ABORTED, SessionState.INVALID}:
            return EvaluationResult(
                ex.exercise_id,
                EvaluationStatus.FAILED if session.state == SessionState.ABORTED else EvaluationStatus.NOT_EVALUATED,
                dict(session.metrics),
                ["Missing telemetry or aborted session"],
                ["Re-run exercise cleanly without aborting"],
                str(session.metrics.get("evidence_level", "NONE")),
            )

        raw_status = session.metrics.get("status", "NOT_EVALUATED")
        if raw_status == "PASSED":
            st = EvaluationStatus.PASSED
        elif raw_status == "PASSED_WITH_LIMITATIONS":
            st = EvaluationStatus.PASSED_WITH_LIMITATIONS
        elif raw_status == "FAILED":
            st = EvaluationStatus.FAILED
        else:
            st = EvaluationStatus.NOT_EVALUATED

        failed = [] if st in {EvaluationStatus.PASSED, EvaluationStatus.PASSED_WITH_LIMITATIONS} else [f"Exercise {ex.exercise_id} returned {raw_status}"]
        sugg = [] if not failed else [f"Repeat {ex.exercise_id} and review {ex.module_id} guidance"]
        return EvaluationResult(
            ex.exercise_id,
            st,
            dict(session.metrics),
            failed,
            sugg,
            str(session.metrics.get("evidence_level", "LEVEL_A")),
        )
