"""Deterministic rule-based training recommendation engine (no LLM)."""

from dataclasses import dataclass
from .evaluation_engine import EvaluationResult, EvaluationStatus


@dataclass(frozen=True)
class TrainingRecommendation:
    recommendation_id: str
    suggested_exercise: str
    reason: str
    priority: str


class RecommendationEngine:
    """Generates deterministic recommendations from actual evaluation outcomes."""

    def recommend(self, results: list[EvaluationResult]) -> list[TrainingRecommendation]:
        recs: list[TrainingRecommendation] = []
        for idx, r in enumerate(results):
            if r.status in {EvaluationStatus.FAILED, EvaluationStatus.BLOCKED}:
                recs.append(
                    TrainingRecommendation(
                        recommendation_id=f"rec-{idx + 1}",
                        suggested_exercise=r.exercise_id,
                        reason="; ".join(r.failed_criteria) or "Exercise not passed",
                        priority="HIGH",
                    )
                )
            elif r.measured.get("recovery_count", 0) > 2:
                recs.append(
                    TrainingRecommendation(
                        recommendation_id=f"rec-{idx + 1}",
                        suggested_exercise="MOB_005",
                        reason=f"High recovery_count={r.measured['recovery_count']}",
                        priority="MEDIUM",
                    )
                )
            elif r.measured.get("command_rejection_count", 0) > 0:
                recs.append(
                    TrainingRecommendation(
                        recommendation_id=f"rec-{idx + 1}",
                        suggested_exercise="SAFE_003",
                        reason="Command rejections observed; review CP7 command validation",
                        priority="MEDIUM",
                    )
                )
        return recs
