"""Deterministic match replay engine comparing original and replayed decisions/scores."""

from dataclasses import dataclass

from .event_collector import CompetitionEvent, EventSource, EvidenceLevel
from .event_ledger import EventLedger
from .game_state import GameStateManager
from .match_manager import MatchManager
from .referee_engine import RefereeEngine
from .rule_loader import load_provisional_test_registry


@dataclass(frozen=True)
class ReplayComparison:
    consistent: bool
    original_score: int
    replayed_score: int
    original_decisions: list[str]
    replayed_decisions: list[str]
    discrepancies: list[str]


class MatchReplayEngine:
    """Replays a completed match ledger deterministically without live simulator state."""

    def replay(self, ledger: EventLedger, allow_provisional_scoring: bool = True) -> ReplayComparison:
        snap = next(r["payload"] for r in ledger.records if r["record_type"] == "MATCH_SNAPSHOT")
        registry = load_provisional_test_registry()
        match = MatchManager(
            match_id=snap["match_id"],
            robots=snap["robots"],
            registry=registry,
            duration_s=float(snap["duration_s"]),
        )
        game_state = GameStateManager()
        for obj in snap.get("initial_objects", []):
            game_state.register_object(
                obj["object_id"],
                obj["object_type"],
                tuple(obj.get("initial_xyz_m", (0.0, 0.0, 0.0))),
            )

        match.start(0.0)
        ref = RefereeEngine(match, game_state, allow_provisional_scoring=allow_provisional_scoring)

        orig_decisions = [
            r["payload"]["decision"] for r in ledger.records if r["record_type"] == "DECISION"
        ]
        orig_score = sum(
            int(r["payload"]["score_delta"])
            for r in ledger.records
            if r["record_type"] == "SCORE_TRANSACTION"
        )

        replayed_decisions: list[str] = []
        for rec in ledger.records:
            if rec["record_type"] != "EVENT":
                continue
            p = rec["payload"]
            ev = CompetitionEvent(
                event_id=p["event_id"],
                match_id=p["match_id"],
                timestamp_s=float(p["timestamp_s"]),
                robot_id=p["robot_id"],
                event_type=p["event_type"],
                source=EventSource(p["source"]),
                evidence_level=EvidenceLevel(int(p["evidence_level"])),
                object_id=p.get("object_id"),
                zone_id=p.get("zone_id"),
                position_xyz_m=tuple(p["position_xyz_m"]) if p.get("position_xyz_m") else None,
                evidence_refs=list(p.get("evidence_refs", [])),
                confidence=float(p.get("confidence", 1.0)),
                mission_id=p.get("mission_id"),
                reporter_robot_id=p.get("reporter_robot_id"),
                requested_score_delta=p.get("requested_score_delta"),
                uses_ground_truth_for_autonomy=bool(p.get("uses_ground_truth_for_autonomy", False)),
                payload=dict(p.get("payload", {})),
            )
            dec = ref.process_event(ev, ev.timestamp_s)
            replayed_decisions.append(dec.decision.value)

        replayed_score = ref.scoring.total_score
        discrepancies: list[str] = []
        if orig_score != replayed_score:
            discrepancies.append(f"Score mismatch: original={orig_score}, replayed={replayed_score}")
        if orig_decisions != replayed_decisions:
            discrepancies.append(f"Decision mismatch: original={orig_decisions}, replayed={replayed_decisions}")

        return ReplayComparison(
            consistent=len(discrepancies) == 0,
            original_score=orig_score,
            replayed_score=replayed_score,
            original_decisions=orig_decisions,
            replayed_decisions=replayed_decisions,
            discrepancies=discrepancies,
        )
