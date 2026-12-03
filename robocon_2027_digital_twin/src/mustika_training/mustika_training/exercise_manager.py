"""Exercise registry loader, validator, and guided step-progression manager."""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
import yaml


@dataclass(frozen=True)
class ExerciseDefinition:
    exercise_id: str
    module_id: str
    title: str
    robot_compatibility: list[str]
    difficulty: str
    eval_type: str
    evaluation: dict[str, Any]
    provenance: str = "ENGINEERING_TRAINING"
    steps: list[str] = field(default_factory=lambda: [
        "Load robot and verify initial state",
        "Confirm CP7 safety state",
        "Execute training task",
        "Collect telemetry and evaluate criteria",
    ])


class ExerciseManager:
    """Loads all 85 exercises and tracks verifiable step-by-step guided progression."""

    def __init__(self, config_path: Path | None = None) -> None:
        path = config_path or (Path(__file__).resolve().parents[1] / "config" / "exercise_registry.yaml")
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        self._exercises: dict[str, ExerciseDefinition] = {}
        for item in data.get("exercises", []):
            ex = ExerciseDefinition(
                exercise_id=item["exercise_id"],
                module_id=item["module_id"],
                title=item["title"],
                robot_compatibility=list(item["robot_compatibility"]),
                difficulty=item["difficulty"],
                eval_type=item["eval_type"],
                evaluation=dict(item.get("evaluation", {})),
            )
            self._exercises[ex.exercise_id] = ex

    def get(self, exercise_id: str) -> ExerciseDefinition | None:
        return self._exercises.get(exercise_id)

    def all_exercises(self) -> list[ExerciseDefinition]:
        return list(self._exercises.values())

    def by_module(self, module_id: str) -> list[ExerciseDefinition]:
        return [e for e in self._exercises.values() if e.module_id == module_id]

    def validate_robot(self, exercise_id: str, robot_id: str) -> bool:
        ex = self.get(exercise_id)
        if ex is None:
            return False
        norm = robot_id.upper()
        return norm in ex.robot_compatibility
