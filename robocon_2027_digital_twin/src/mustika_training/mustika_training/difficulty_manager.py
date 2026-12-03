"""Difficulty and guidance level configuration loader."""

from pathlib import Path
import yaml


class DifficultyManager:
    def __init__(self, config_path: Path | None = None) -> None:
        path = config_path or (Path(__file__).resolve().parents[1] / "config" / "difficulty_levels.yaml")
        self._levels = yaml.safe_load(path.read_text(encoding="utf-8")).get("difficulty_levels", {})

    def get_config(self, level: str) -> dict:
        return dict(self._levels.get(level.upper(), self._levels["BEGINNER"]))
