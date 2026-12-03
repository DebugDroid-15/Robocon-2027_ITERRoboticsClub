"""Persistent SQLite3 training history store (sessions, evaluations, achievements)."""

import json
from pathlib import Path
import sqlite3
from typing import Any

from .evaluation_engine import EvaluationResult
from .session_manager import TrainingSession


class TrainingHistoryStore:
    """SQLite3 persistence for training sessions and evaluation outcomes."""

    def __init__(self, db_path: Path | str = ":memory:") -> None:
        self.db_path = str(db_path)
        if self.db_path != ":memory:":
            Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self._init_schema()

    def _init_schema(self) -> None:
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS sessions (
                session_id TEXT PRIMARY KEY,
                learner_id TEXT NOT NULL,
                robot_id TEXT NOT NULL,
                module_id TEXT NOT NULL,
                exercise_id TEXT NOT NULL,
                attempt_number INTEGER NOT NULL,
                state TEXT NOT NULL,
                evaluation_status TEXT NOT NULL,
                metrics_json TEXT NOT NULL,
                evidence_level TEXT NOT NULL
            )
            """
        )
        self._conn.commit()

    def save_session(self, sess: TrainingSession, eval_res: EvaluationResult | None = None) -> None:
        ev_status = eval_res.status.value if eval_res else sess.evaluation_status
        ev_level = eval_res.evidence_level if eval_res else str(sess.metrics.get("evidence_level", "NONE"))
        self._conn.execute(
            """
            INSERT OR REPLACE INTO sessions
            (session_id, learner_id, robot_id, module_id, exercise_id, attempt_number, state, evaluation_status, metrics_json, evidence_level)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                sess.session_id,
                sess.learner_id,
                sess.robot_id,
                sess.module_id,
                sess.exercise_id,
                sess.attempt_number,
                sess.state.value,
                ev_status,
                json.dumps(sess.metrics),
                ev_level,
            ),
        )
        self._conn.commit()

    def list_sessions(self, learner_id: str | None = None) -> list[dict[str, Any]]:
        if learner_id:
            cur = self._conn.execute(
                "SELECT session_id, learner_id, robot_id, module_id, exercise_id, attempt_number, state, evaluation_status, metrics_json, evidence_level FROM sessions WHERE learner_id = ?",
                (learner_id,),
            )
        else:
            cur = self._conn.execute(
                "SELECT session_id, learner_id, robot_id, module_id, exercise_id, attempt_number, state, evaluation_status, metrics_json, evidence_level FROM sessions"
            )
        rows = []
        for r in cur.fetchall():
            rows.append({
                "session_id": r[0],
                "learner_id": r[1],
                "robot_id": r[2],
                "module_id": r[3],
                "exercise_id": r[4],
                "attempt_number": r[5],
                "state": r[6],
                "evaluation_status": r[7],
                "metrics": json.loads(r[8]),
                "evidence_level": r[9],
            })
        return rows

    def close(self) -> None:
        self._conn.close()
