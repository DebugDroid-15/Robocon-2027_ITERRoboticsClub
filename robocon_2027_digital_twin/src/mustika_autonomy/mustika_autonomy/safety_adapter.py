"""Safety adapter wrapping CP7 control adapters without bypassing safety or E-stop."""

from pathlib import Path
import sys

_CTRL_DIR = Path(__file__).resolve().parents[2] / "mustika_control"
if str(_CTRL_DIR) not in sys.path:
    sys.path.insert(0, str(_CTRL_DIR))

from mustika_control.adapters import BR27ControlAdapter, MockControlBackend, TR27ControlAdapter
from mustika_control.safety import SafetyState
from mustika_control.validation import CommandSource, RobotCommand


class AutonomySafetyAdapter:
    """Routes all autonomy commands through CP7 CommandSource.AUTONOMY validation and safety."""

    def __init__(self, robot_id: str, control_adapter=None) -> None:
        self.robot_id = robot_id.lower()
        if control_adapter is not None:
            self.control = control_adapter
        elif self.robot_id in {"br", "br27"}:
            self.control = BR27ControlAdapter(MockControlBackend())
        elif self.robot_id in {"tr", "tr27"}:
            self.control = TR27ControlAdapter(MockControlBackend())
        else:
            raise ValueError(f"Unsupported robot_id '{robot_id}'")

    @property
    def safety_state(self) -> SafetyState:
        return self.control.supervisor.state

    @property
    def is_estopped_or_faulted(self) -> bool:
        return (
            self.control.supervisor.state
            in {SafetyState.ESTOP_ACTIVE, SafetyState.FAULT_LATCHED, SafetyState.STOPPING}
            or self.control.faults.has_blocking_fault()
        )

    def arm_for_autonomy(self, now_s: float) -> bool:
        """Arm only when not estopped or fault-latched; autonomy cannot clear latched E-stop."""
        if self.is_estopped_or_faulted:
            return False
        ok, _ = self.control.arm(now_s)
        return bool(ok)

    def trigger_estop(self, now_s: float, reason: str = "Autonomy E-stop") -> None:
        self.control.trigger_estop(now_s, reason)

    def send_velocity(
        self,
        now_s: float,
        vx_m_s: float = 0.0,
        vy_m_s: float = 0.0,
        wz_rad_s: float = 0.0,
        climb_authorized: bool = False,
    ) -> tuple[bool, str]:
        if self.is_estopped_or_faulted:
            self.control.backend.emergency_stop_zero()
            return False, f"SAFETY_BLOCKED:{self.safety_state.value}"

        cmd = RobotCommand(
            robot_id=self.control.robot_id,
            source=CommandSource.AUTONOMY,
            timestamp_s=now_s,
            vx_m_s=vx_m_s,
            vy_m_s=vy_m_s,
            wz_rad_s=wz_rad_s,
            climb_authorized=climb_authorized,
            mode="NORMAL",
        )
        return self.control.process_command(cmd, now_s)

    def send_manipulation(
        self,
        now_s: float,
        joint_targets: dict[str, float] | None = None,
        vacuum_active: bool | None = None,
    ) -> tuple[bool, str]:
        if self.is_estopped_or_faulted:
            self.control.backend.emergency_stop_zero()
            return False, f"SAFETY_BLOCKED:{self.safety_state.value}"

        cmd = RobotCommand(
            robot_id=self.control.robot_id,
            source=CommandSource.AUTONOMY,
            timestamp_s=now_s,
            joint_targets=joint_targets or {},
            vacuum_active=vacuum_active,
            mode="NORMAL",
        )
        return self.control.process_command(cmd, now_s)

    def halt(self, now_s: float) -> tuple[bool, str]:
        if self.is_estopped_or_faulted:
            self.control.backend.emergency_stop_zero()
            return False, f"SAFETY_BLOCKED:{self.safety_state.value}"
        cmd = RobotCommand(
            robot_id=self.control.robot_id,
            source=CommandSource.AUTONOMY,
            timestamp_s=now_s,
            vx_m_s=0.0,
            vy_m_s=0.0,
            wz_rad_s=0.0,
            mode="NORMAL",
        )
        return self.control.process_command(cmd, now_s)
