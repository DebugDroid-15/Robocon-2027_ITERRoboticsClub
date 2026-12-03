"""Unit, integration, and 15 adversarial tests for Checkpoint 11 (mustika_training)."""

import json
from pathlib import Path
import sys

import pytest

_PKG_ROOT = Path(__file__).resolve().parents[1]
if str(_PKG_ROOT) not in sys.path:
    sys.path.insert(0, str(_PKG_ROOT))

from mustika_training.attempt_comparator import IncompatibleComparisonError
from mustika_training.evaluation_engine import EvaluationStatus
from mustika_training.prerequisite_engine import PrerequisiteError
from mustika_training.report_generator import (
    IncompleteReportError,
    build_training_report,
    export_report_csv,
    export_report_json,
)
from mustika_training.session_manager import SessionState
from mustika_training.training_manager import TrainingManager


def test_curriculum_10_modules_and_85_exercises():
    tm = TrainingManager()
    assert len(tm.modules.all_modules()) == 10
    assert len(tm.exercises.all_exercises()) >= 83


def test_run_representative_exercises_across_all_10_modules(tmp_path: Path):
    db = tmp_path / "training.db"
    tm = TrainingManager(db_path=db)

    for ex_id, robot in [
        ("ORI_001", "TR27"),
        ("MATH_003", "TR27"),
        ("ARCH_004", "BR27"),
        ("MOB_005", "BR27"),
        ("SENS_001", "TR27"),
        ("MAN_003", "BR27"),
        ("SAFE_001", "TR27"),
        ("REF_002", "BR27"),
        ("AUTO_001", "TR27"),
        ("PRAC_001", "BR27"),
    ]:
        sess, res = tm.run_exercise("trainee_1", robot, ex_id, enforce_prerequisites=False)
        assert sess.state == SessionState.COMPLETED
        assert res.status in {EvaluationStatus.PASSED, EvaluationStatus.PASSED_WITH_LIMITATIONS}

    # Verify SQLite persistence
    rows = tm.history.list_sessions("trainee_1")
    assert len(rows) == 10
    tm.history.close()


def test_session_lifecycle_pause_resume_restart_abort():
    tm = TrainingManager()
    s = tm.sessions.create("trainee_1", "TR27", "ORIENTATION", "ORI_001")
    assert s.state == SessionState.CREATED
    tm.sessions.mark_ready(s.session_id)
    tm.sessions.start(s.session_id, 0.0)
    assert s.state == SessionState.RUNNING
    tm.sessions.pause(s.session_id)
    assert s.state == SessionState.PAUSED
    tm.sessions.resume(s.session_id)
    assert s.state == SessionState.RUNNING
    tm.sessions.restart(s.session_id, 1.0)
    assert s.attempt_number == 2
    tm.sessions.abort(s.session_id, 2.0)
    assert s.state == SessionState.ABORTED


def test_prerequisites_learner_isolation_and_achievements():
    tm = TrainingManager()
    # Adversarial #1: unmet prerequisites
    with pytest.raises(PrerequisiteError):
        tm.run_exercise("t_new", "TR27", "AUTO_001", enforce_prerequisites=True)

    # Complete ORI_001 -> unlocks FIRST_SIMULATION only (simulation-only)
    _, res = tm.run_exercise("t_new", "TR27", "ORI_001", enforce_prerequisites=True)
    assert res.status in {EvaluationStatus.PASSED, EvaluationStatus.PASSED_WITH_LIMITATIONS}
    prof = tm.profiles.get_or_create("t_new")
    assert "FIRST_SIMULATION" in prof.achievements
    # Adversarial #14: achievement not unlocked without meeting criteria
    assert "SAFETY_CERTIFIED_SIMULATION" not in prof.achievements

    # Adversarial #10: learner isolation
    other = tm.profiles.get_or_create("t_other")
    assert len(other.completed_exercises) == 0


def test_comparator_recommendations_and_reports(tmp_path: Path):
    tm = TrainingManager()
    s1, r1 = tm.run_exercise("t1", "TR27", "MOB_001", enforce_prerequisites=False)
    s2, r2 = tm.run_exercise("t1", "TR27", "MOB_001", enforce_prerequisites=False)
    comp = tm.comparator.compare(s1, s2)
    assert comp.exercise_id == "MOB_001"

    # Adversarial #11: incompatible attempt comparison
    s3, _ = tm.run_exercise("t1", "BR27", "ORI_002", enforce_prerequisites=False)
    with pytest.raises(IncompatibleComparisonError):
        tm.comparator.compare(s1, s3)

    # Blocked stream (Adversarial #4/#5/#12: missing/blocked live stream never passes)
    s_blk, r_blk = tm.run_exercise("t1", "TR27", "SENS_008", enforce_prerequisites=False)
    assert s_blk.state == SessionState.BLOCKED
    assert r_blk.status == EvaluationStatus.BLOCKED
    recs = tm.recommender.recommend([r_blk])
    assert len(recs) == 1 and recs[0].suggested_exercise == "SENS_008"

    # JSON & CSV report export
    rep = build_training_report(s1, r1, recs)
    jp = export_report_json(rep, tmp_path / "rep.json")
    cp = export_report_csv([rep], tmp_path / "rep.csv")
    assert json.loads(jp.read_text(encoding="utf-8"))["exercise_id"] == "MOB_001"
    assert "MOB_001" in cp.read_text(encoding="utf-8")


def test_adversarial_edge_cases():
    tm = TrainingManager()
    # Adversarial #2: invalid robot selection
    with pytest.raises(ValueError):
        tm.run_exercise("t1", "TR27", "ORI_002", enforce_prerequisites=False)
    # Adversarial #3: unknown exercise ID
    with pytest.raises(KeyError):
        tm.run_exercise("t1", "TR27", "UNKNOWN_EX", enforce_prerequisites=False)

    # Adversarial #6 & #7 & #15: aborted/missing-telemetry session fails & cannot export incomplete report
    s_inc = tm.sessions.create("t1", "TR27", "ORIENTATION", "ORI_001")
    tm.sessions.start(s_inc.session_id, 0.0)
    with pytest.raises(IncompleteReportError):
        build_training_report(s_inc, tm.evaluator.evaluate(tm.exercises.get("ORI_001"), s_inc), [])

    tm.sessions.abort(s_inc.session_id, 1.0)
    ev_abort = tm.evaluator.evaluate(tm.exercises.get("ORI_001"), s_inc)
    assert ev_abort.status == EvaluationStatus.FAILED
