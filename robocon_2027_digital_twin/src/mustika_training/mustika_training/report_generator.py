"""Training report generator supporting JSON and CSV exports."""

import csv
import json
from pathlib import Path
from typing import Any

from .evaluation_engine import EvaluationResult
from .recommendation_engine import TrainingRecommendation
from .session_manager import SessionState, TrainingSession


class IncompleteReportError(ValueError):
    """Raised when attempting to export an incomplete/unevaluated session report."""


def build_training_report(
    session: TrainingSession,
    evaluation: EvaluationResult,
    recommendations: list[TrainingRecommendation],
) -> dict[str, Any]:
    if session.state in {SessionState.CREATED, SessionState.READY, SessionState.RUNNING, SessionState.PAUSED}:
        raise IncompleteReportError(f"Cannot export report for active/incomplete session {session.session_id} ({session.state.value})")
    return {
        "learner_id": session.learner_id,
        "session_id": session.session_id,
        "robot_id": session.robot_id,
        "module_id": session.module_id,
        "exercise_id": session.exercise_id,
        "attempt_number": session.attempt_number,
        "start_time_s": session.start_time_s,
        "end_time_s": session.end_time_s,
        "result": evaluation.status.value,
        "evidence_level": evaluation.evidence_level,
        "metrics": evaluation.measured,
        "failed_criteria": evaluation.failed_criteria,
        "recommendations": [
            {"id": r.recommendation_id, "exercise": r.suggested_exercise, "reason": r.reason, "priority": r.priority}
            for r in recommendations
        ],
        "simulation_limitations": [
            "Simulation-only evaluation; physical hardware validation (Level C) not performed.",
            "Grasping and vacuum interactions remain synthetic/provisional.",
        ],
    }


def export_report_json(report: dict[str, Any], out_path: Path) -> Path:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return out_path


def export_report_csv(reports: list[dict[str, Any]], out_path: Path) -> Path:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["learner_id", "session_id", "robot_id", "module_id", "exercise_id", "attempt_number", "result", "evidence_level"]
    with out_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for r in reports:
            writer.writerow({k: r.get(k, "") for k in fieldnames})
    return out_path
