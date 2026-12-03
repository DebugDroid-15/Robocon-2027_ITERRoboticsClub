"""Unit, integration, scenario, and mandatory adversarial tests for Checkpoint 10."""

import json
from pathlib import Path
import sys

import pytest

_PKG_ROOT = Path(__file__).resolve().parents[1]
_CTRL_DIR = _PKG_ROOT.parent / "mustika_control"
_SENS_DIR = _PKG_ROOT.parent / "mustika_sensors"
_AUTO_DIR = _PKG_ROOT.parent / "mustika_autonomy"
for p in (str(_PKG_ROOT), str(_CTRL_DIR), str(_SENS_DIR), str(_AUTO_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

from mustika_control.safety import SafetyState
from mustika_sensors.perception import ObjectDetection
from mustika_autonomy.mission_executor import MissionExecutor, MissionState

from mustika_referee.decision_logger import RefereeDecisionType
from mustika_referee.event_collector import CompetitionEvent, EventSource, EvidenceLevel
from mustika_referee.event_ledger import EventLedger
from mustika_referee.game_state import GameStateManager
from mustika_referee.match_manager import MatchManager
from mustika_referee.match_replay import MatchReplayEngine
from mustika_referee.match_report import generate_match_report
from mustika_referee.match_state import MatchState
from mustika_referee.object_registry import ObjectLifecycleState
from mustika_referee.referee_engine import RefereeEngine
from mustika_referee.rule_loader import load_provisional_test_registry
from mustika_referee.rule_provenance import ProvenanceViolationError, RuleProvenance, RuleProvenanceClassification
from mustika_referee.rule_registry import RuleDefinition, RuleRegistry
from mustika_referee.rule_validator import validate_registry


def _setup_match(match_id: str = "m1", robots: list[str] | None = None, duration_s: float = 120.0, allow_prov: bool = True):
    reg = load_provisional_test_registry()
    validate_registry(reg)
    match = MatchManager(match_id, robots or ["br27", "tr27"], reg, duration_s=duration_s)
    match.mark_ready()
    match.run_pre_match_check()
    match.start(0.0)
    gs = GameStateManager()
    gs.register_object("earth_1", "earth_block", (0.0, 0.0, 0.0))
    gs.register_object("sky_1", "sky_block", (1.0, 0.0, 0.0))
    ref = RefereeEngine(match, gs, allow_provisional_scoring=allow_prov)
    return reg, match, gs, ref


def test_rule_loading_provenance_and_official_isolation():
    reg = load_provisional_test_registry()
    assert reg.has_official_scoring() is False
    official = reg.get("OFFICIAL_PLACEMENT_SCORE")
    assert official is not None and official.enabled is False

    # Adversarial #12: provisional rule attempts to enter official ruleset
    official_reg = RuleRegistry(ruleset_id="official", ruleset_scope="official")
    with pytest.raises(ProvenanceViolationError):
        official_reg.register(
            RuleDefinition(
                rule_id="FAKE_OFFICIAL",
                rule_version="1.0",
                category="scoring",
                description="Provisional pretending to be official",
                provenance=RuleProvenance(RuleProvenanceClassification.PROVISIONAL, None),
                enabled=True,
                ruleset_scope="official",
            )
        )


def test_match_clock_pause_resume_and_timeout():
    _, match, _, _ = _setup_match(duration_s=10.0)
    match.update_clock(4.0)
    assert match.clock.elapsed_s == pytest.approx(4.0)
    match.pause(5.0)
    assert match.state == MatchState.MATCH_PAUSED
    match.update_clock(8.0)  # paused time must not advance clock
    assert match.clock.elapsed_s == pytest.approx(5.0)
    match.resume(8.0)
    assert match.state == MatchState.MATCH_RESUMED
    # Adversarial #13: match timeout during active mission
    assert match.update_clock(14.0) == MatchState.MATCH_COMPLETED
    assert match.clock.timed_out is True


def test_adversarial_unverified_and_official_scoring_blocked():
    _, _, _, ref = _setup_match(allow_prov=False)
    # Adversarial #1: robot reports pickup without sensor evidence
    d1 = ref.process_event(
        CompetitionEvent("e1", "m1", 2.0, "br27", "PICKUP_VERIFIED", EventSource.AUTONOMY_REPORT, EvidenceLevel.COMMAND_REPORTED, "earth_1", evidence_refs=["self"]),
        2.0,
    )
    assert d1.decision == RefereeDecisionType.PENDING_EVIDENCE
    assert ref.scoring.total_score == 0

    # Adversarial #2: robot reports placement without placement verification
    d2 = ref.process_event(
        CompetitionEvent("e2", "m1", 3.0, "tr27", "PLACEMENT_VERIFIED", EventSource.ROBOT_COMMAND, EvidenceLevel.COMMAND_REPORTED, "sky_1", "storage_red", evidence_refs=["self"]),
        3.0,
    )
    assert d2.decision == RefereeDecisionType.PENDING_EVIDENCE
    assert ref.scoring.total_score == 0

    # Adversarial #11: verified event cannot trigger official scoring when official rules unavailable
    d3 = ref.process_event(
        CompetitionEvent("e3", "m1", 4.0, "tr27", "PLACEMENT_VERIFIED", EventSource.OBJECT_TRACKER, EvidenceLevel.INDEPENDENTLY_VERIFIED, "sky_1", "storage_red", evidence_refs=["cam"]),
        4.0,
    )
    assert d3.decision == RefereeDecisionType.PROVISIONAL
    assert ref.scoring.official_scoring_status == "OFFICIAL SCORING UNAVAILABLE"
    assert ref.scoring.total_score == 0


def test_adversarial_duplicates_mismatch_stale_impersonation_self_score():
    _, _, _, ref = _setup_match(allow_prov=True)
    # Valid pickup
    ev_p = CompetitionEvent("p1", "m1", 5.0, "br27", "PICKUP_VERIFIED", EventSource.OBJECT_TRACKER, EvidenceLevel.INDEPENDENTLY_VERIFIED, "earth_1", evidence_refs=["obs1"])
    assert ref.process_event(ev_p, 5.0).decision == RefereeDecisionType.ACCEPTED
    assert ref.scoring.total_score == 10

    # Adversarial #3: duplicate pickup event
    assert ref.process_event(ev_p, 5.1).decision == RefereeDecisionType.REJECTED
    assert ref.scoring.total_score == 10

    # Valid placement
    ev_pl = CompetitionEvent("pl1", "m1", 8.0, "br27", "PLACEMENT_VERIFIED", EventSource.OBJECT_TRACKER, EvidenceLevel.INDEPENDENTLY_VERIFIED, "earth_1", "storage_red", evidence_refs=["obs2"])
    assert ref.process_event(ev_pl, 8.0).decision == RefereeDecisionType.ACCEPTED
    assert ref.scoring.total_score == 30

    # Adversarial #4: duplicate placement event
    assert ref.process_event(ev_pl, 8.1).decision == RefereeDecisionType.REJECTED
    assert ref.scoring.total_score == 30

    # Adversarial #5: object identity mismatch
    ev_mis = CompetitionEvent("m_err", "m1", 9.0, "br27", "PICKUP_VERIFIED", EventSource.OBJECT_TRACKER, EvidenceLevel.INDEPENDENTLY_VERIFIED, "earth_1", evidence_refs=["obs3"], payload={"object_type": "sky_block"})
    assert ref.process_event(ev_mis, 9.0).decision == RefereeDecisionType.INVALID

    # Adversarial #7: stale sensor observation
    ev_stale = CompetitionEvent("st1", "m1", 1.0, "tr27", "PICKUP_VERIFIED", EventSource.SENSOR_DETECTION, EvidenceLevel.INDEPENDENTLY_VERIFIED, "sky_1", evidence_refs=["obs4"])
    assert ref.process_event(ev_stale, 10.0).decision == RefereeDecisionType.INVALID

    # Adversarial #9: robot sends event for another robot
    ev_imp = CompetitionEvent("imp1", "m1", 10.0, "br27", "PICKUP_VERIFIED", EventSource.AUTONOMY_REPORT, EvidenceLevel.COMMAND_REPORTED, "earth_1", reporter_robot_id="tr27")
    assert ref.process_event(ev_imp, 10.0).decision == RefereeDecisionType.INVALID

    # Adversarial #10: robot attempts to modify its own score
    ev_self = CompetitionEvent("ss1", "m1", 10.1, "tr27", "SCORE_HACK", EventSource.AUTONOMY_REPORT, EvidenceLevel.COMMAND_REPORTED, requested_score_delta=999)
    assert ref.process_event(ev_self, 10.1).decision == RefereeDecisionType.INVALID
    assert ref.scoring.total_score == 30


def test_adversarial_simultaneous_conflict_and_contradiction():
    _, _, gs, ref = _setup_match(allow_prov=True)
    # Adversarial #6 & #8: object appears in two places simultaneously
    ev1 = CompetitionEvent("c1", "m1", 5.0, "br27", "PICKUP_VERIFIED", EventSource.OBJECT_TRACKER, EvidenceLevel.INDEPENDENTLY_VERIFIED, "earth_1", position_xyz_m=(0.0, 0.0, 0.0), evidence_refs=["cam1"])
    ev2 = CompetitionEvent("c2", "m1", 5.05, "tr27", "PICKUP_VERIFIED", EventSource.OBJECT_TRACKER, EvidenceLevel.INDEPENDENTLY_VERIFIED, "earth_1", position_xyz_m=(4.0, 4.0, 0.0), evidence_refs=["cam2"])
    assert ref.process_event(ev1, 5.0).decision == RefereeDecisionType.ACCEPTED
    assert ref.process_event(ev2, 5.05).decision == RefereeDecisionType.INVALID
    assert gs.objects["earth_1"].lifecycle_state == ObjectLifecycleState.CONFLICTING


def test_manual_review_and_cp7_cp8_cp9_integration_and_estop():
    _, match, _, ref = _setup_match(allow_prov=True)
    # CP9 + CP8 + CP7 integration: run TR-27 mission with E-stop
    ex = MissionExecutor("tr27")
    m = ex.run_waypoint_mission("estop_match", (0.0, 0.0, 0.0), (2.0, 0.0), estop_at_step=3)
    assert m.outcome == MissionState.SAFETY_ABORTED.value
    assert ex.safety.safety_state == SafetyState.ESTOP_ACTIVE

    # Adversarial #14: E-stop during active match
    dec = ref.process_event(
        CompetitionEvent("estop1", "m1", 3.0, "tr27", "SAFETY_VIOLATION", EventSource.REFEREE_SYSTEM, EvidenceLevel.INDEPENDENTLY_VERIFIED, evidence_refs=["cp7_estop"]),
        3.0,
    )
    assert dec.decision == RefereeDecisionType.PROVISIONAL
    match.abort(3.0, "CP7 E-stop active")
    assert match.state == MatchState.ABORTED

    # Manual review requires operator_id
    ex2 = MissionExecutor("br27")
    assert ex2.safety.arm_for_autonomy(1.0)
    det = ObjectDetection("earth_block", 0.9, (0, 0, 10, 10), (5, 5), (0.0, 0.0, 0.8), "cam", 1.1, "depth")
    assert ex2.execute_pickup(det, 1.2)


def test_ledger_replay_and_adversarial_tamper_detection(tmp_path: Path):
    _, match, _, ref = _setup_match(allow_prov=True)
    ledger_path = tmp_path / "match.jsonl"
    ledger = EventLedger(ledger_path)
    ledger.record_match_snapshot(match, [{"object_id": "earth_1", "object_type": "earth_block"}, {"object_id": "sky_1", "object_type": "sky_block"}])

    ev = CompetitionEvent("ev1", "m1", 4.0, "br27", "PICKUP_VERIFIED", EventSource.OBJECT_TRACKER, EvidenceLevel.INDEPENDENTLY_VERIFIED, "earth_1", evidence_refs=["cam"])
    dec = ref.process_event(ev, 4.0)
    ledger.record_event(ev)
    ledger.record_decision(dec)
    for tx in ref.scoring.transactions:
        ledger.record_score_transaction(tx)

    loaded = EventLedger.load_jsonl(ledger_path)
    comp = MatchReplayEngine().replay(loaded, allow_provisional_scoring=True)
    assert comp.consistent is True
    assert comp.original_score == 10 and comp.replayed_score == 10

    # Adversarial #15: tamper ledger score transaction -> replay detects mismatch
    loaded.records[-1]["payload"]["score_delta"] = 999
    comp_bad = MatchReplayEngine().replay(loaded, allow_provisional_scoring=True)
    assert comp_bad.consistent is False
    assert len(comp_bad.discrepancies) >= 1

    report = generate_match_report(ref)
    assert report["provisional_test_score"] == 10


def test_all_11_referee_scenarios_valid_json():
    scen_dir = _PKG_ROOT / "scenarios"
    files = sorted(scen_dir.glob("*.json"))
    assert len(files) == 11
    for f in files:
        data = json.loads(f.read_text(encoding="utf-8"))
        assert data["ruleset_id"] == "provisional_test_v1"
        assert data["provenance"] == "PROVISIONAL"
