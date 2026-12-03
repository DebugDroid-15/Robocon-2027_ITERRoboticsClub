"""Guided exercise executor coordinating step progression and simulation execution."""

from .exercise_manager import ExerciseManager
from .session_manager import SessionManager, SessionState, TrainingSession
from .simulation_adapter import SimulationAdapter


class ExerciseExecutor:
    """Executes guided training exercises and records step completion."""

    def __init__(self, exercises: ExerciseManager, sessions: SessionManager, sim: SimulationAdapter | None = None) -> None:
        self.exercises = exercises
        self.sessions = sessions
        self.sim = sim or SimulationAdapter()

    def run_guided(self, session: TrainingSession) -> TrainingSession:
        ex = self.exercises.get(session.exercise_id)
        if ex is None:
            return self.sessions.end(session.session_id, SessionState.INVALID, session.start_time_s)
        if not self.exercises.validate_robot(ex.exercise_id, session.robot_id):
            return self.sessions.end(session.session_id, SessionState.INVALID, session.start_time_s)

        self.sessions.start(session.session_id, sim_time_s=0.0)
        for idx in range(len(ex.steps)):
            session.current_step_idx = idx
            session.completed_steps.append(idx)

        result = self.sim.execute(ex, session.robot_id)
        session.metrics = result
        status = result.get("status", "NOT_EVALUATED")
        session.evaluation_status = status

        if status == "BLOCKED":
            return self.sessions.end(session.session_id, SessionState.BLOCKED, 1.0)
        if status in {"PASSED", "PASSED_WITH_LIMITATIONS"}:
            return self.sessions.end(session.session_id, SessionState.COMPLETED, 1.0)
        return self.sessions.end(session.session_id, SessionState.FAILED, 1.0)
