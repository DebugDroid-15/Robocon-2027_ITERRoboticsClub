"""Append-only JSONL match event, decision, and score-transaction ledger."""

from dataclasses import asdict
import json
from pathlib import Path
from typing import Any

from .decision_logger import RefereeDecision
from .event_collector import CompetitionEvent
from .match_manager import MatchManager
from .scoring_engine import ScoreTransaction


class EventLedger:
    """Append-only JSONL ledger preserving immutable match records and snapshots."""

    def __init__(self, path: Path | None = None) -> None:
        self.path = path
        self.records: list[dict[str, Any]] = []

    def _append(self, record_type: str, payload: dict[str, Any]) -> None:
        entry = {"record_type": record_type, "payload": payload}
        self.records.append(entry)
        if self.path is not None:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with self.path.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(entry) + "\n")

    def record_match_snapshot(self, match: MatchManager, initial_objects: list[dict[str, Any]]) -> None:
        self._append(
            "MATCH_SNAPSHOT",
            {
                "match_id": match.match_id,
                "robots": match.robots,
                "duration_s": match.clock.duration_s,
                "ruleset_id": match.registry.ruleset_id,
                "rules": [
                    {"rule_id": r.rule_id, "rule_version": r.rule_version, "enabled": r.enabled}
                    for r in match.registry.all_rules()
                ],
                "initial_objects": initial_objects,
            },
        )

    def record_event(self, event: CompetitionEvent) -> None:
        d = asdict(event)
        d["source"] = event.source.value
        d["evidence_level"] = int(event.evidence_level)
        self._append("EVENT", d)

    def record_decision(self, decision: RefereeDecision) -> None:
        d = asdict(decision)
        d["decision"] = decision.decision.value
        self._append("DECISION", d)

    def record_score_transaction(self, tx: ScoreTransaction) -> None:
        self._append("SCORE_TRANSACTION", asdict(tx))

    @classmethod
    def load_jsonl(cls, path: Path) -> "EventLedger":
        ledger = cls(path=None)
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                ledger.records.append(json.loads(line))
        return ledger
