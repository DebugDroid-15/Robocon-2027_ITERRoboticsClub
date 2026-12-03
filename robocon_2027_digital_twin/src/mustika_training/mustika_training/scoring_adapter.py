"""Adapter exposing CP10 referee scoring without claiming official RoboCon scores."""

from typing import Any


class ScoringAdapter:
    def summarize_referee_metrics(self, metrics: dict[str, Any]) -> dict[str, Any]:
        return {
            "official_scoring_status": "OFFICIAL SCORING UNAVAILABLE",
            "provisional_score": metrics.get("provisional_score", 0),
            "accepted_events": metrics.get("accepted_events", 0),
        }
