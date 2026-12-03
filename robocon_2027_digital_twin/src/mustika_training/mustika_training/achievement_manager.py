"""Simulation-only achievement framework requiring measurable completion criteria."""

from dataclasses import dataclass
from pathlib import Path
import yaml

from .exercise_manager import ExerciseManager
from .learner_profile import LearnerProfile


@dataclass(frozen=True)
class Achievement:
    achievement_id: str
    title: str
    required_module: str
    min_passed_exercises: int
    simulation_only: bool = True


class AchievementManager:
    def __init__(self, exercises: ExerciseManager, config_path: Path | None = None) -> None:
        self.exercises = exercises
        path = config_path or (Path(__file__).resolve().parents[1] / "config" / "achievement_registry.yaml")
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        self.achievements = [
            Achievement(
                achievement_id=a["id"],
                title=a["title"],
                required_module=a["required_module"],
                min_passed_exercises=int(a["min_passed_exercises"]),
                simulation_only=bool(a.get("simulation_only", True)),
            )
            for a in data.get("achievements", [])
        ]

    def evaluate_unlocks(self, profile: LearnerProfile) -> list[str]:
        unlocked: list[str] = []
        for ach in self.achievements:
            mod_ids = {e.exercise_id for e in self.exercises.by_module(ach.required_module)}
            passed_in_mod = len(mod_ids.intersection(profile.completed_exercises))
            if passed_in_mod >= ach.min_passed_exercises:
                profile.achievements.add(ach.achievement_id)
                unlocked.append(ach.achievement_id)
        return unlocked
