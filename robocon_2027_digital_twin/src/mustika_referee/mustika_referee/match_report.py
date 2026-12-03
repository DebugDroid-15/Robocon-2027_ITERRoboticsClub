"""Final auditable match report generator."""

from dataclasses import asdict
from typing import Any

from .referee_engine import RefereeEngine


def generate_match_report(referee: RefereeEngine) -> dict[str, Any]:
    """Produce a complete auditable match summary distinguishing official vs provisional scoring."""
    return {
        "match_id": referee.match.match_id,
        "robots": referee.match.robots,
        "match_state": referee.match.state.value,
        "elapsed_s": referee.match.clock.elapsed_s,
        "duration_s": referee.match.clock.duration_s,
        "duration_provenance": referee.match.duration_provenance,
        "official_scoring_status": referee.scoring.official_scoring_status,
        "provisional_test_score": referee.scoring.total_score,
        "score_transactions": [asdict(tx) for tx in referee.scoring.transactions],
        "penalties": [asdict(p) for p in referee.penalties.records],
        "decisions_count": len(referee.decisions.decisions),
        "rejections_count": len(referee.validator.rejection_log),
        "game_state_conflicts": list(referee.game_state.conflicts),
    }
