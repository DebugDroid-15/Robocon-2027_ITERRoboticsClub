"""Reusable pickup state machine with explicit transitions and failure states."""

from enum import Enum


class PickupState(str, Enum):
    IDLE = "IDLE"
    OBJECT_SEARCH = "OBJECT_SEARCH"
    OBJECT_DETECTED = "OBJECT_DETECTED"
    OBJECT_VALIDATION = "OBJECT_VALIDATION"
    APPROACH_PLANNING = "APPROACH_PLANNING"
    APPROACHING = "APPROACHING"
    FINAL_ALIGNMENT = "FINAL_ALIGNMENT"
    MANIPULATOR_PREPARATION = "MANIPULATOR_PREPARATION"
    GRASP_ATTEMPT = "GRASP_ATTEMPT"
    GRASP_VERIFICATION = "GRASP_VERIFICATION"
    PICKUP_COMPLETE = "PICKUP_COMPLETE"
    OBJECT_LOST = "OBJECT_LOST"
    APPROACH_FAILED = "APPROACH_FAILED"
    ALIGNMENT_FAILED = "ALIGNMENT_FAILED"
    MANIPULATOR_TIMEOUT = "MANIPULATOR_TIMEOUT"
    GRASP_FAILED = "GRASP_FAILED"
    SAFETY_ABORTED = "SAFETY_ABORTED"


class PickupStateMachine:
    def __init__(self) -> None:
        self.state = PickupState.IDLE
        self.history: list[PickupState] = [PickupState.IDLE]

    def transition(self, next_state: PickupState) -> None:
        self.state = next_state
        self.history.append(next_state)
