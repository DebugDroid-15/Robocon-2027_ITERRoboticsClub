"""Curriculum module registry loader and validator."""

from dataclasses import dataclass
from pathlib import Path
import yaml


@dataclass(frozen=True)
class TrainingModule:
    module_id: str
    title: str
    order: int
    prerequisites: list[str]
    default_difficulty: str
    learning_objectives: list[str]


class ModuleRegistry:
    """Loads and validates the 10 MUSTIKA ROBOCON 2027 training modules."""

    def __init__(self, config_path: Path | None = None) -> None:
        path = config_path or (Path(__file__).resolve().parents[1] / "config" / "module_registry.yaml")
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        self._modules: dict[str, TrainingModule] = {}
        for m in data.get("modules", []):
            mod = TrainingModule(
                module_id=m["module_id"],
                title=m["title"],
                order=int(m["order"]),
                prerequisites=list(m.get("prerequisites", [])),
                default_difficulty=m["default_difficulty"],
                learning_objectives=list(m.get("learning_objectives", [])),
            )
            self._modules[mod.module_id] = mod

    def get(self, module_id: str) -> TrainingModule | None:
        return self._modules.get(module_id)

    def all_modules(self) -> list[TrainingModule]:
        return sorted(self._modules.values(), key=lambda m: m.order)
