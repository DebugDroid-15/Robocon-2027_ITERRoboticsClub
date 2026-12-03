"""Independent competition referee engine evaluating events against versioned rules."""

from .decision_logger import DecisionLogger, RefereeDecision, RefereeDecisionType
from .event_collector import CompetitionEvent, EventCollector
from .event_validator import EventValidator
from .event_verifier import EventVerifier
from .game_state import GameStateManager
from .match_manager import MatchManager
from .object_registry import ObjectLifecycleState
from .penalty_engine import PenaltyEngine
from .rule_evaluator import RuleEvaluator
from .scoring_engine import ScoringEngine


class RefereeEngine:
    """Evaluates competition events independently of robot autonomy processes."""

    def __init__(
        self,
        match: MatchManager,
        game_state: GameStateManager,
        allow_provisional_scoring: bool = False,
    ) -> None:
        self.match = match
        self.game_state = game_state
        self.allow_provisional_scoring = allow_provisional_scoring
        self.collector = EventCollector()
        self.validator = EventValidator()
        self.verifier = EventVerifier()
        self.evaluator = RuleEvaluator()
        self.scoring = ScoringEngine(match.match_id, match.registry)
        self.penalties = PenaltyEngine()
        self.decisions = DecisionLogger()
        self.pending_review_events: dict[str, CompetitionEvent] = {}

    def process_event(self, event: CompetitionEvent, current_sim_time_s: float) -> RefereeDecision:
        self.collector.submit(event)

        if not self.match.is_active:
            return self.decisions.log(
                self.match.match_id, event.event_id, None, RefereeDecisionType.REJECTED,
                f"Match not active ({self.match.state.value})", [], [event.event_id], None, "SYSTEM", current_sim_time_s,
            )

        val = self.validator.validate(event, self.match, self.game_state, current_sim_time_s)
        if not val.valid:
            dtype = RefereeDecisionType.REJECTED if val.is_duplicate else RefereeDecisionType.INVALID
            return self.decisions.log(
                self.match.match_id, event.event_id, None, dtype,
                val.reason, [], event.evidence_refs, None, "VALIDATION", current_sim_time_s,
            )

        # Update game-state observations
        if event.object_id is not None:
            if event.event_type in {"PICKUP_ATTEMPT", "PLACEMENT_ATTEMPT"}:
                self.game_state.record_robot_report(event.object_id, event.event_type, event.timestamp_s)
            elif event.event_type == "PICKUP_VERIFIED":
                ok = self.game_state.record_independent_observation(
                    event.object_id, ObjectLifecycleState.INTERACTION_VERIFIED, event.timestamp_s,
                    event.position_xyz_m, event.zone_id, event.robot_id,
                )
                if not ok:
                    return self.decisions.log(
                        self.match.match_id, event.event_id, None, RefereeDecisionType.INVALID,
                        "Contradictory simultaneous object observation", [], event.evidence_refs, None, "GAME_STATE", current_sim_time_s,
                    )
            elif event.event_type == "PLACEMENT_VERIFIED":
                ok = self.game_state.record_independent_observation(
                    event.object_id, ObjectLifecycleState.PLACEMENT_VERIFIED, event.timestamp_s,
                    event.position_xyz_m, event.zone_id, event.robot_id,
                )
                if not ok:
                    return self.decisions.log(
                        self.match.match_id, event.event_id, None, RefereeDecisionType.INVALID,
                        "Contradictory simultaneous object observation", [], event.evidence_refs, None, "GAME_STATE", current_sim_time_s,
                    )

        # Check penalty triggers
        pen_rule = self.evaluator.match_penalty_rule(event, self.match.registry)
        if pen_rule is not None:
            rec = self.penalties.evaluate(event, pen_rule)
            if rec is not None:
                if rec.score_delta != 0 and self.allow_provisional_scoring:
                    self.scoring.apply_transaction(
                        event.event_id, pen_rule, int(event.evidence_level), event.timestamp_s,
                        rec.score_delta, f"Penalty {pen_rule.rule_id}",
                    )
                return self.decisions.log(
                    self.match.match_id, event.event_id, pen_rule.rule_id, RefereeDecisionType.PROVISIONAL,
                    f"Penalty applied under {pen_rule.rule_id}", event.evidence_refs, [],
                    pen_rule.rule_version, pen_rule.provenance.classification.value, current_sim_time_s,
                )

        # Check scoring rules
        score_rule = self.evaluator.match_scoring_rule(event, self.match.registry)
        if score_rule is not None:
            ver = self.verifier.verify(event, required_level=score_rule.min_verification_level)
            if not ver.verified:
                self.pending_review_events[event.event_id] = event
                return self.decisions.log(
                    self.match.match_id, event.event_id, score_rule.rule_id, RefereeDecisionType.PENDING_EVIDENCE,
                    ver.reason, [], event.evidence_refs, score_rule.rule_version,
                    score_rule.provenance.classification.value, current_sim_time_s,
                )
            if not self.allow_provisional_scoring and not self.match.registry.has_official_scoring():
                return self.decisions.log(
                    self.match.match_id, event.event_id, score_rule.rule_id, RefereeDecisionType.PROVISIONAL,
                    "Verified event recorded; official scoring unavailable", event.evidence_refs, [],
                    score_rule.rule_version, score_rule.provenance.classification.value, current_sim_time_s,
                )
            self.scoring.apply_transaction(
                event.event_id, score_rule, int(ver.level), event.timestamp_s,
                int(score_rule.scoring_points or 0), f"Verified {event.event_type}",
            )
            return self.decisions.log(
                self.match.match_id, event.event_id, score_rule.rule_id, RefereeDecisionType.ACCEPTED,
                f"Accepted under {score_rule.rule_id}", event.evidence_refs, [],
                score_rule.rule_version, score_rule.provenance.classification.value, current_sim_time_s,
            )

        return self.decisions.log(
            self.match.match_id, event.event_id, None, RefereeDecisionType.NO_ACTION,
            f"Recorded non-scoring event {event.event_type}", event.evidence_refs, [], None, "SYSTEM", current_sim_time_s,
        )

    def manual_review(self, event_id: str, accept: bool, operator_id: str, reason: str, sim_time_s: float) -> RefereeDecision:
        if not operator_id:
            raise ValueError("Manual review requires an attributable operator_id")
        ev = self.pending_review_events.pop(event_id, None)
        if ev is None:
            raise KeyError(f"No pending review event '{event_id}'")
        dtype = RefereeDecisionType.ACCEPTED if accept else RefereeDecisionType.REJECTED
        return self.decisions.log(
            self.match.match_id, event_id, None, dtype,
            f"Manual review by {operator_id}: {reason}", ev.evidence_refs, [], None, "OPERATOR_REVIEW", sim_time_s,
            operator_id=operator_id,
        )
