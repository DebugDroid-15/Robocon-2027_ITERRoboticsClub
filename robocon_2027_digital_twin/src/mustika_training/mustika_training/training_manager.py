"""Top-level training platform orchestrator."""

from pathlib import Path

from .achievement_manager import AchievementManager
from .attempt_comparator import AttemptComparator
from .evaluation_engine import EvaluationEngine, EvaluationResult, EvaluationStatus
from .exercise_executor import ExerciseExecutor
from .exercise_manager import ExerciseManager
from .learner_profile import LearnerProfileManager
from .module_registry import ModuleRegistry
from .performance_collector import PerformanceCollector
from .prerequisite_engine import PrerequisiteEngine
from .progress_tracker import ProgressTracker
from .recommendation_engine import RecommendationEngine
from .session_manager import SessionManager, TrainingSession
from .training_history import TrainingHistoryStore


class TrainingManager:
    """Coordinates curriculum, prerequisites, guided execution, evaluation, and persistence."""

    def __init__(self, db_path: Path | str = ":memory:") -> None:
        self.modules = ModuleRegistry()
        self.exercises = ExerciseManager()
        self.sessions = SessionManager()
        self.profiles = LearnerProfileManager()
        self.prerequisites = PrerequisiteEngine(self.modules)
        self.executor = ExerciseExecutor(self.exercises, self.sessions)
        self.collector = PerformanceCollector()
        self.evaluator = EvaluationEngine()
        self.progress = ProgressTracker(self.exercises)
        self.comparator = AttemptComparator()
        self.recommender = RecommendationEngine()
        self.achievements = AchievementManager(self.exercises)
        self.history = TrainingHistoryStore(db_path=db_path)

    def run_exercise(
        self,
        learner_id: str,
        robot_id: str,
        exercise_id: str,
        guidance_level: str = "BEGINNER",
        enforce_prerequisites: bool = True,
    ) -> tuple[TrainingSession, EvaluationResult]:
        ex = self.exercises.get(exercise_id)
        if ex is None:
            raise KeyError(f"Unknown exercise_id '{exercise_id}'")
        if not self.exercises.validate_robot(exercise_id, robot_id):
            raise ValueError(f"Robot '{robot_id}' incompatible with '{exercise_id}' ({ex.robot_compatibility})")

        profile = self.profiles.get_or_create(learner_id)
        if enforce_prerequisites:
            self.prerequisites.check_module_access(ex.module_id, profile)

        attempt_num = sum(
            1 for s in self.sessions.sessions.values()
            if s.learner_id == learner_id and s.exercise_id == exercise_id
        ) + 1
        sess = self.sessions.create(learner_id, robot_id, ex.module_id, exercise_id, guidance_level, attempt_num)
        self.sessions.mark_ready(sess.session_id)
        self.executor.run_guided(sess)
        eval_res = self.evaluator.evaluate(ex, sess)
        sess.evaluation_status = eval_res.status.value
        profile.attempt_ids.append(sess.session_id)

        if eval_res.status in {EvaluationStatus.PASSED, EvaluationStatus.PASSED_WITH_LIMITATIONS}:
            self.progress.record_pass(profile, ex.exercise_id, ex.module_id)
            self.achievements.evaluate_unlocks(profile)

        self.history.save_session(sess, eval_res)
        return sess, eval_res
