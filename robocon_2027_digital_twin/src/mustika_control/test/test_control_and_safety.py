from pathlib import Path
import sys
import pytest

PKG_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PKG_DIR))

from mustika_control.adapters import BR27ControlAdapter, MockControlBackend, TR27ControlAdapter
from mustika_control.interlocks import InterlockViolationError
from mustika_control.safety import SafetyState
from mustika_control.validation import CommandSource, CommandValidationError, RobotCommand


def test_command_validation_rejects_invalid_and_disarmed() -> None:
    backend = MockControlBackend()
    br = BR27ControlAdapter(backend)

    # Disarmed rejection
    with pytest.raises(CommandValidationError, match="disarmed"):
        br.process_command(RobotCommand("br", CommandSource.TELEOP, 1.0, vx_m_s=0.5), now_s=1.0)

    assert br.arm(1.0)[0] is True

    # NaN / Inf / stale / wrong robot / out-of-range
    with pytest.raises(CommandValidationError, match="non-finite"):
        br.process_command(RobotCommand("br", CommandSource.TELEOP, 1.1, vx_m_s=float("nan")), now_s=1.1)
    with pytest.raises(CommandValidationError, match="stale"):
        br.process_command(RobotCommand("br", CommandSource.TELEOP, 0.1, vx_m_s=0.5), now_s=1.5)
    with pytest.raises(CommandValidationError, match="robot_id mismatch"):
        br.process_command(RobotCommand("tr", CommandSource.TELEOP, 1.5, vx_m_s=0.5), now_s=1.5)
    with pytest.raises(CommandValidationError, match="exceeds limit"):
        br.process_command(RobotCommand("br", CommandSource.TELEOP, 1.5, vx_m_s=5.0), now_s=1.5)
    assert len(br.diagnostics_log) >= 5


def test_arbitration_priority_and_handover() -> None:
    backend = MockControlBackend()
    tr = TR27ControlAdapter(backend)
    tr.arm(1.0)

    assert tr.process_command(RobotCommand("tr", CommandSource.AUTONOMY, 1.0, vx_m_s=0.6), now_s=1.0)[0] is True
    # Lower priority TELEOP is preempted while AUTONOMY is fresh
    ok, _ = tr.process_command(RobotCommand("tr", CommandSource.TELEOP, 1.1, vx_m_s=0.2), now_s=1.1)
    assert ok is False
    assert backend.last_twist == (0.6, 0.0, 0.0)

    # After TTL expiry (0.5 s), TELEOP can take over
    ok2, _ = tr.process_command(RobotCommand("tr", CommandSource.TELEOP, 1.7, vx_m_s=0.2), now_s=1.7)
    assert ok2 is True
    assert backend.last_twist == (0.2, 0.0, 0.0)


def test_estop_during_motion_and_safe_reset() -> None:
    backend = MockControlBackend()
    tr = TR27ControlAdapter(backend)
    tr.arm(1.0)
    tr.process_command(RobotCommand("tr", CommandSource.AUTONOMY, 1.0, vx_m_s=0.8, vacuum_active=True), now_s=1.0)
    assert backend.last_twist == (0.8, 0.0, 0.0)
    assert backend.vacuum_active is True

    # E-stop zeroes velocity, disables vacuum, latches ESTOP_ACTIVE
    tr.trigger_estop(1.2, "test e-stop")
    assert tr.supervisor.state == SafetyState.ESTOP_ACTIVE
    assert backend.last_twist == (0.0, 0.0, 0.0)
    assert backend.vacuum_active is False

    # Reset fails while E-stop input still asserted
    assert tr.reset_safety(1.3)[0] is False

    # Release input & reset -> transitions to DISARMED (does NOT auto-arm or move)
    tr.supervisor.release_estop_input()
    assert tr.reset_safety(1.4)[0] is True
    assert tr.supervisor.state == SafetyState.DISARMED
    with pytest.raises(CommandValidationError, match="disarmed"):
        tr.process_command(RobotCommand("tr", CommandSource.AUTONOMY, 1.5, vx_m_s=0.5), now_s=1.5)


def test_watchdog_and_paused_sim_time() -> None:
    backend = MockControlBackend()
    br = BR27ControlAdapter(backend)
    br.arm(1.0)
    br.watchdog.kick_command(1.0)

    # Paused simulation must NOT trip watchdog even if wall time advances
    assert br.watchdog.check(sim_time_s=1.0, wall_time_s=10.0, sim_paused=True, faults=br.faults, supervisor=br.supervisor) == []

    # Active simulation advancing past command_timeout_s (0.5 s) trips COMMAND_TIMEOUT
    tripped = br.watchdog.check(sim_time_s=1.7, wall_time_s=10.7, sim_paused=False, faults=br.faults, supervisor=br.supervisor)
    assert "COMMAND_TIMEOUT" in tripped
    assert br.supervisor.state == SafetyState.FAULT_LATCHED


def test_br_and_tr_interlocks_and_namespace_isolation() -> None:
    br = BR27ControlAdapter(MockControlBackend())
    tr = TR27ControlAdapter(MockControlBackend())
    br.arm(1.0)
    tr.arm(1.0)

    # BR climbing requires explicit climb_authorized=True
    with pytest.raises(InterlockViolationError, match="climb_authorized"):
        br.process_command(RobotCommand("br", CommandSource.AUTONOMY, 1.0, joint_targets={"br_front_left_climb_joint": 0.1}), now_s=1.0)
    assert br.faults.has_critical_fault() is True
    assert br.faults.clear_faults(allow_critical=False)[0] is False
    assert br.faults.clear_faults(allow_critical=True)[0] is True

    # BR high-lift + climb interlock
    with pytest.raises(InterlockViolationError, match="high-lift"):
        br.process_command(
            RobotCommand("br", CommandSource.AUTONOMY, 1.1, joint_targets={"br_mast_joint": 0.25, "br_front_left_climb_joint": 0.1}, climb_authorized=True),
            now_s=1.1,
        )

    # TR vacuum + ball quill conflict
    with pytest.raises(InterlockViolationError, match="ball quill"):
        tr.process_command(
            RobotCommand("tr", CommandSource.AUTONOMY, 1.0, joint_targets={"tr_ball_quill_joint": 0.05}, vacuum_active=True),
            now_s=1.0,
        )

    assert br.namespace == "/br" and tr.namespace == "/tr"
