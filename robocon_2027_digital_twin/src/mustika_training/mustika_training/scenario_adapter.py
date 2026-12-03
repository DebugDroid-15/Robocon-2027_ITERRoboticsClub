"""Adapter loading existing CP5, CP9, and CP10 scenario definitions."""

import json
from pathlib import Path


class ScenarioAdapter:
    """Resolves scenario JSONs across mustika_autonomy and mustika_referee."""

    def __init__(self) -> None:
        self._src_root = Path(__file__).resolve().parents[2]

    def load_autonomy_scenario(self, name: str) -> dict:
        p = self._src_root / "mustika_autonomy" / "scenarios" / f"{name}.json"
        return json.loads(p.read_text(encoding="utf-8"))

    def load_referee_scenario(self, name: str) -> dict:
        p = self._src_root / "mustika_referee" / "scenarios" / f"{name}.json"
        return json.loads(p.read_text(encoding="utf-8"))
