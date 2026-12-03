"""Bounded recovery manager for blocked paths, sensor loss, and manipulation retries."""

from enum import Enum


class RecoveryAction(str, Enum):
    REPLAN = "REPLAN"
    BACKOFF = "BACKOFF"
    REACQUIRE = "REACQUIRE"
    SAFE_ABORT = "SAFE_ABORT"


class RecoveryManager:
    """Enforces strictly bounded recovery attempts so autonomy never loops infinitely."""

    def __init__(
        self,
        max_replan_attempts: int = 3,
        max_backoff_attempts: int = 2,
        max_reacquire_attempts: int = 2,
    ) -> None:
        self.max_replan_attempts = max_replan_attempts
        self.max_backoff_attempts = max_backoff_attempts
        self.max_reacquire_attempts = max_reacquire_attempts
        self.replan_count = 0
        self.backoff_count = 0
        self.reacquire_count = 0
        self.history: list[tuple[str, RecoveryAction]] = []

    def reset(self) -> None:
        self.replan_count = 0
        self.backoff_count = 0
        self.reacquire_count = 0
        self.history.clear()

    @property
    def total_attempts(self) -> int:
        return self.replan_count + self.backoff_count + self.reacquire_count

    def request_recovery(self, reason: str) -> RecoveryAction:
        """Select the next bounded recovery action or SAFE_ABORT when budgets are exhausted."""
        norm = reason.upper()
        if norm in {"PATH_BLOCKED", "DEVIATED"}:
            if self.replan_count < self.max_replan_attempts:
                self.replan_count += 1
                self.history.append((norm, RecoveryAction.REPLAN))
                return RecoveryAction.REPLAN
            if self.backoff_count < self.max_backoff_attempts:
                self.backoff_count += 1
                self.history.append((norm, RecoveryAction.BACKOFF))
                return RecoveryAction.BACKOFF
        elif norm in {"OBJECT_LOST", "ALIGNMENT_FAILED", "GRASP_FAILED"}:
            if self.reacquire_count < self.max_reacquire_attempts:
                self.reacquire_count += 1
                self.history.append((norm, RecoveryAction.REACQUIRE))
                return RecoveryAction.REACQUIRE

        self.history.append((norm, RecoveryAction.SAFE_ABORT))
        return RecoveryAction.SAFE_ABORT
