# Checkpoint 10 — Event Ledger & Deterministic Replay

- **Ledger (`event_ledger.py`):** Append-only JSONL storing `MATCH_SNAPSHOT` (robots, duration, rule versions, initial objects), `EVENT`, `DECISION`, and `SCORE_TRANSACTION`.
- **Replay (`match_replay.py`):** `MatchReplayEngine.replay()` reconstructs `MatchManager` and `GameStateManager` from the ledger without live simulator dependencies, re-evaluates every `EVENT`, and returns `ReplayComparison` flagging any score or decision discrepancies.
