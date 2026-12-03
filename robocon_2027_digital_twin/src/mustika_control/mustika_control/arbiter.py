"""Deterministic command arbitration per robot (Checkpoint 7)."""

from dataclasses import dataclass
from .validation import CommandSource, RobotCommand

DEFAULT_PRIORITIES: dict[CommandSource, int] = {
    CommandSource.ESTOP: 100,
    CommandSource.SAFETY_SUPERVISOR: 80,
    CommandSource.AUTONOMY: 50,
    CommandSource.TELEOP: 30,
    CommandSource.TEST_DIAGNOSTIC: 10,
}


@dataclass
class ActiveCommand:
    command: RobotCommand
    priority: int


class CommandArbiter:
    """Single-active-source priority arbiter with handover logging and TTL expiry."""

    def __init__(self, robot_id: str, command_ttl_s: float = 0.5) -> None:
        self.robot_id = robot_id
        self.command_ttl_s = command_ttl_s
        self._active: ActiveCommand | None = None
        self.handover_log: list[str] = []

    def submit(self, cmd: RobotCommand, now_s: float) -> tuple[bool, str]:
        """Submit a validated command. Returns (accepted, reason)."""
        self.prune_expired(now_s)
        prio = DEFAULT_PRIORITIES[cmd.source]
        if self._active is not None:
            if prio < self._active.priority:
                reason = f"preempted by higher-priority source {self._active.command.source.value}"
                self.handover_log.append(f"[{self.robot_id}] t={now_s:.3f} REJECT {cmd.source.value}: {reason}")
                return False, reason
            if cmd.source != self._active.command.source:
                self.handover_log.append(
                    f"[{self.robot_id}] t={now_s:.3f} HANDOVER {self._active.command.source.value} -> {cmd.source.value}"
                )
        else:
            self.handover_log.append(f"[{self.robot_id}] t={now_s:.3f} ACTIVE {cmd.source.value}")

        self._active = ActiveCommand(cmd, prio)
        return True, "accepted"

    def prune_expired(self, now_s: float) -> None:
        if self._active is not None:
            if (now_s - self._active.command.timestamp_s) > self.command_ttl_s:
                src = self._active.command.source.value
                self.handover_log.append(f"[{self.robot_id}] t={now_s:.3f} EXPIRED {src}")
                self._active = None

    def get_active(self, now_s: float) -> RobotCommand | None:
        self.prune_expired(now_s)
        return self._active.command if self._active else None

    def clear(self) -> None:
        self._active = None
