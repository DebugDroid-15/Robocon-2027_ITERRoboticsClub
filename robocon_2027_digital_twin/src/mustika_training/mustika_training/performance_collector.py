"""Performance telemetry collector preserving missing-metric honesty."""

from typing import Any
from .session_manager import TrainingSession


class PerformanceCollector:
    """Extracts available metrics from a TrainingSession without fabricating missing values."""

    def collect(self, session: TrainingSession) -> dict[str, Any]:
        raw = dict(session.metrics)
        if not raw:
            return {"telemetry_available": False, "evidence_level": "NONE"}
        raw["telemetry_available"] = True
        return raw
