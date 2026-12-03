"""Reusable placement state machine with explicit transitions and failure states."""

from enum import Enum


class PlacementState(str, Enum):
    IDLE = "IDLE"
    TARGET_VALIDATION = "TARGET_VALIDATION"
    PLACEMENT_PLANNING = "PLACEMENT_PLANNING"
    NAVIGATION = "NAVIGATION"
    POSITION_ALIGNMENT = "POSITION_ALIGNMENT"
    MANIPULATOR_POSITIONING = "MANIPULATOR_POSITIONING"
    RELEASE_ATTEMPT = "RELEASE_ATTEMPT"
    RELEASE_VERIFICATION = "RELEASE_VERIFICATION"
    PLACEMENT_COMPLETE = "PLACEMENT_COMPLETE"
    TARGET_UNREACHABLE = "TARGET_UNREACHABLE"
    PLACEMENT_COLLISION = "PLACEMENT_COLLISION"
    RELEASE_FAILED = "RELEASE_FAILED"
    OBJECT_STATE_UNCERTAIN = "OBJECT_STATE_UNCERTAIN"
    SAFETY_ABORTED = "SAFETY_ABORTED"


class PlacementStateMachine:
    def __init__(self) -> None:
        self.state = PlacementState.IDLE
        self.history: list[PlacementState] = [PlacementState.IDLE]

    def transition(self, next_state: PlacementState) -> None:
        self.state = next_state
        self.history.append(next_state)
