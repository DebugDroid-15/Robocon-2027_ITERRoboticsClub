"""Configurable prerequisite checker for modules and exercises."""

from .learner_profile import LearnerProfile
from .module_registry import ModuleRegistry


class PrerequisiteError(PermissionError):
    """Raised when a learner attempts a module/exercise with unmet prerequisites."""


class PrerequisiteEngine:
    def __init__(self, modules: ModuleRegistry) -> None:
        self.modules = modules

    def unmet_prerequisites(self, module_id: str, profile: LearnerProfile) -> list[str]:
        mod = self.modules.get(module_id)
        if mod is None:
            return [f"Unknown module {module_id}"]
        return [p for p in mod.prerequisites if p not in profile.completed_modules]

    def check_module_access(self, module_id: str, profile: LearnerProfile) -> None:
        unmet = self.unmet_prerequisites(module_id, profile)
        if unmet:
            raise PrerequisiteError(f"Unmet prerequisites for {module_id}: {unmet}")
