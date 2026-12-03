"""Non-PII local learner profile management."""

from dataclasses import dataclass, field


@dataclass
class LearnerProfile:
    learner_id: str
    selected_robot: str = "TR27"
    completed_exercises: set[str] = field(default_factory=set)
    completed_modules: set[str] = field(default_factory=set)
    achievements: set[str] = field(default_factory=set)
    attempt_ids: list[str] = field(default_factory=list)

    def reset(self) -> None:
        self.completed_exercises.clear()
        self.completed_modules.clear()
        self.achievements.clear()
        self.attempt_ids.clear()


class LearnerProfileManager:
    """Manages isolated local test learner profiles (no PII)."""

    def __init__(self) -> None:
        self._profiles: dict[str, LearnerProfile] = {}

    def get_or_create(self, learner_id: str) -> LearnerProfile:
        if learner_id not in self._profiles:
            self._profiles[learner_id] = LearnerProfile(learner_id=learner_id)
        return self._profiles[learner_id]

    def reset_profile(self, learner_id: str) -> None:
        if learner_id in self._profiles:
            self._profiles[learner_id].reset()
