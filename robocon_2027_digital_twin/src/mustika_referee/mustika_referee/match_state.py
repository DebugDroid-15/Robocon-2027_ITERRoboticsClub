"""Competition match state machine definitions."""

from enum import Enum


class MatchState(str, Enum):
    CREATED = "CREATED"
    READY = "READY"
    PRE_MATCH_CHECK = "PRE_MATCH_CHECK"
    ARMED = "ARMED"
    MATCH_RUNNING = "MATCH_RUNNING"
    MATCH_PAUSED = "MATCH_PAUSED"
    MATCH_RESUMED = "MATCH_RESUMED"
    MATCH_COMPLETED = "MATCH_COMPLETED"
    ABORTED = "ABORTED"
    DISQUALIFIED = "DISQUALIFIED"
    FAULTED = "FAULTED"
    INVALID = "INVALID"
