"""Tracks learner completion across modules and exercises."""

from .exercise_manager import ExerciseManager
from .learner_profile import LearnerProfile


class ProgressTracker:
    def __init__(self, exercises: ExerciseManager) -> None:
        self.exercises = exercises

    def record_pass(self, profile: LearnerProfile, exercise_id: str, module_id: str) -> None:
        profile.completed_exercises.add(exercise_id)
        mod_exs = {e.exercise_id for e in self.exercises.by_module(module_id)}
        if mod_exs and mod_exs.issubset(profile.completed_exercises):
            profile.completed_modules.add(module_id)

    def module_completion_pct(self, profile: LearnerProfile, module_id: str) -> float:
        mod_exs = self.exercises.by_module(module_id)
        if not mod_exs:
            return 0.0
        done = sum(1 for e in mod_exs if e.exercise_id in profile.completed_exercises)
        return 100.0 * done / len(mod_exs)
