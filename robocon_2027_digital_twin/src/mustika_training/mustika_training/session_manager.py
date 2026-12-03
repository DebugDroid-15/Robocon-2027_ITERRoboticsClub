"""Deterministic training session lifecycle and state management."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Any
import uuid


class SessionState(str, Enum):
    CREATED = "CREATED"
    READY = "READY"
    RUNNING = "RUNNING"
    PAUSED = "PAUSED"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    ABORTED = "ABORTED"
    BLOCKED = "BLOCKED"
    INVALID = "INVALID"


@dataclass
class TrainingSession:
    session_id: str
    learner_id: str
    robot_id: str
    module_id: str
    exercise_id: str
    guidance_level: str = "BEGINNER"
    attempt_number: int = 1
    state: SessionState = SessionState.CREATED
    current_step_idx: int = 0
    completed_steps: list[int] = field(default_factory=list)
    start_time_s: float = 0.0
    end_time_s: float | None = None
    metrics: dict[str, Any] = field(default_factory=dict)
    evaluation_status: str = "NOT_EVALUATED"


class SessionManager:
    """Manages training session creation, pause/resume, restart, abort, and lookup."""

    def __init__(self) -> None:
        self.sessions: dict[str, TrainingSession] = {}

    def create(
        self,
        learner_id: str,
        robot_id: str,
        module_id: str,
        exercise_id: str,
        guidance_level: str = "BEGINNER",
        attempt_number: int = 1,
    ) -> TrainingSession:
        sid = f"sess-{uuid.uuid4().hex[:10]}"
        sess = TrainingSession(
            session_id=sid,
            learner_id=learner_id,
            robot_id=robot_id.upper(),
            module_id=module_id,
            exercise_id=exercise_id,
            guidance_level=guidance_level,
            attempt_number=attempt_number,
        )
        self.sessions[sid] = sess
        return sess

    def mark_ready(self, session_id: str) -> TrainingSession:
        s = self.sessions[session_id]
        s.state = SessionState.READY
        return s

    def start(self, session_id: str, sim_time_s: float = 0.0) -> TrainingSession:
        s = self.sessions[session_id]
        s.start_time_s = sim_time_s
        s.state = SessionState.RUNNING
        return s

    def pause(self, session_id: str) -> TrainingSession:
        s = self.sessions[session_id]
        if s.state == SessionState.RUNNING:
            s.state = SessionState.PAUSED
        return s

    def resume(self, session_id: str) -> TrainingSession:
        s = self.sessions[session_id]
        if s.state == SessionState.PAUSED:
            s.state = SessionState.RUNNING
        return s

    def restart(self, session_id: str, sim_time_s: float = 0.0) -> TrainingSession:
        s = self.sessions[session_id]
        s.attempt_number += 1
        s.current_step_idx = 0
        s.completed_steps.clear()
        s.metrics.clear()
        s.start_time_s = sim_time_s
        s.end_time_s = None
        s.evaluation_status = "NOT_EVALUATED"
        s.state = SessionState.RUNNING
        return s

    def end(self, session_id: str, final_state: SessionState, sim_time_s: float) -> TrainingSession:
        s = self.sessions[session_id]
        s.state = final_state
        s.end_time_s = sim_time_s
        return s

    def abort(self, session_id: str, sim_time_s: float) -> TrainingSession:
        return self.end(session_id, SessionState.ABORTED, sim_time_s)
