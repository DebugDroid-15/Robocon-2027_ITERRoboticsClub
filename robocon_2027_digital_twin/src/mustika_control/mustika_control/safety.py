"""Safety supervisor, software E-stop state machine, and watchdogs (Checkpoint 7)."""

from enum import Enum
from .faults import FaultManager, FaultSeverity


class SafetyState(str, Enum):
    DISARMED = "DISARMED"
    ARMED = "ARMED"
    STOPPING = "STOPPING"
    ESTOP_ACTIVE = "ESTOP_ACTIVE"
    FAULT_LATCHED = "FAULT_LATCHED"
    RECOVERY_REQUIRED = "RECOVERY_REQUIRED"


class SafetySupervisor:
    """
    Deterministic simulation safety state machine.
    Starts in DISARMED. E-stop reset NEVER auto-restarts motion; requires explicit re-arm.
    """

    def __init__(self, robot_id: str, fault_manager: FaultManager) -> None:
        self.robot_id = robot_id
        self.faults = fault_manager
        self.state: SafetyState = SafetyState.DISARMED
        self.estop_input_asserted: bool = False
        self.event_log: list[str] = []

    def arm(self, now_s: float) -> tuple[bool, str]:
        if self.estop_input_asserted or self.state == SafetyState.ESTOP_ACTIVE:
            return False, "cannot arm while E-stop is active"
        if self.faults.has_blocking_fault():
            self.state = SafetyState.FAULT_LATCHED
            return False, "cannot arm while blocking fault is latched"
        if self.state == SafetyState.RECOVERY_REQUIRED:
            return False, "explicit reset required before arming"
        self.state = SafetyState.ARMED
        self.event_log.append(f"[{self.robot_id}] t={now_s:.3f} STATE -> ARMED")
        return True, "armed"

    def disarm(self, now_s: float) -> None:
        self.state = SafetyState.DISARMED
        self.event_log.append(f"[{self.robot_id}] t={now_s:.3f} STATE -> DISARMED")

    def trigger_estop(self, now_s: float, reason: str = "software e-stop asserted") -> None:
        self.estop_input_asserted = True
        self.state = SafetyState.ESTOP_ACTIVE
        self.faults.raise_fault("ESTOP_ACTIVATION", FaultSeverity.CRITICAL, now_s, reason)
        self.event_log.append(f"[{self.robot_id}] t={now_s:.3f} ESTOP_ACTIVE: {reason}")

    def release_estop_input(self) -> None:
        self.estop_input_asserted = False

    def reset_safety(self, now_s: float, health_ok: bool = True) -> tuple[bool, str]:
        if self.estop_input_asserted:
            return False, "E-stop input still asserted"
        if not health_ok:
            return False, "robot health checks failed"
        ok, msg = self.faults.clear_faults(allow_critical=True)
        if not ok:
            return False, msg
        # Transitions to DISARMED (never directly to ARMED or moving)
        self.state = SafetyState.DISARMED
        self.event_log.append(f"[{self.robot_id}] t={now_s:.3f} RESET -> DISARMED (explicit re-arm required)")
        return True, "reset to DISARMED"


class Watchdog:
    """Monitors command freshness, feedback freshness, and simulation clock progression."""

    def __init__(
        self,
        robot_id: str,
        command_timeout_s: float = 0.5,
        feedback_timeout_s: float = 1.0,
        clock_stall_timeout_s: float = 2.0,
    ) -> None:
        self.robot_id = robot_id
        self.command_timeout_s = command_timeout_s
        self.feedback_timeout_s = feedback_timeout_s
        self.clock_stall_timeout_s = clock_stall_timeout_s
        self.last_command_s: float | None = None
        self.last_feedback_s: float | None = None
        self.last_sim_clock_s: float | None = None
        self.last_wall_clock_s: float | None = None

    def kick_command(self, sim_time_s: float) -> None:
        self.last_command_s = sim_time_s

    def kick_feedback(self, sim_time_s: float) -> None:
        self.last_feedback_s = sim_time_s

    def check(
        self,
        sim_time_s: float,
        wall_time_s: float,
        sim_paused: bool,
        faults: FaultManager,
        supervisor: SafetySupervisor,
    ) -> list[str]:
        """Evaluate watchdogs. Paused sim-time does NOT trigger command/feedback timeouts."""
        tripped: list[str] = []
        if sim_paused:
            self.last_sim_clock_s = sim_time_s
            self.last_wall_clock_s = wall_time_s
            return tripped

        if self.last_sim_clock_s is not None and self.last_wall_clock_s is not None:
            if sim_time_s <= self.last_sim_clock_s and (wall_time_s - self.last_wall_clock_s) > self.clock_stall_timeout_s:
                faults.raise_fault("SIM_CLOCK_FAILURE", FaultSeverity.STOP, sim_time_s, "simulation /clock stalled")
                supervisor.state = SafetyState.FAULT_LATCHED
                tripped.append("SIM_CLOCK_FAILURE")
        self.last_sim_clock_s = sim_time_s
        self.last_wall_clock_s = wall_time_s

        if supervisor.state == SafetyState.ARMED:
            if self.last_command_s is not None and (sim_time_s - self.last_command_s) > self.command_timeout_s:
                faults.raise_fault("COMMAND_TIMEOUT", FaultSeverity.STOP, sim_time_s, "command freshness timeout")
                supervisor.state = SafetyState.FAULT_LATCHED
                tripped.append("COMMAND_TIMEOUT")
            if self.last_feedback_s is not None and (sim_time_s - self.last_feedback_s) > self.feedback_timeout_s:
                faults.raise_fault("FEEDBACK_TIMEOUT", FaultSeverity.STOP, sim_time_s, "feedback freshness timeout")
                supervisor.state = SafetyState.FAULT_LATCHED
                tripped.append("FEEDBACK_TIMEOUT")
        return tripped
