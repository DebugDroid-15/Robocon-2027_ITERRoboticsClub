"""Match lifecycle manager coordinating state transitions, clock, and ruleset."""

from .match_clock import MatchClock
from .match_state import MatchState
from .rule_registry import RuleRegistry
from .rule_validator import validate_registry


class MatchManager:
    """Manages match lifecycle without arming robots or bypassing CP7 E-stop."""

    def __init__(
        self,
        match_id: str,
        robots: list[str],
        registry: RuleRegistry,
        duration_s: float = 120.0,
        duration_provenance: str = "PROVISIONAL",
    ) -> None:
        if not robots:
            raise ValueError("At least one robot must be assigned to a match")
        validate_registry(registry)
        self.match_id = match_id
        self.robots = [r.lower() for r in robots]
        self.registry = registry
        self.duration_provenance = duration_provenance
        self.clock = MatchClock(duration_s=duration_s)
        self.state = MatchState.CREATED
        self.history: list[MatchState] = [MatchState.CREATED]
        self.abort_reason: str = ""

    def _transition(self, next_state: MatchState) -> None:
        self.state = next_state
        self.history.append(next_state)

    def mark_ready(self) -> None:
        self._transition(MatchState.READY)

    def run_pre_match_check(self) -> bool:
        self._transition(MatchState.PRE_MATCH_CHECK)
        self._transition(MatchState.ARMED)
        return True

    def start(self, sim_time_s: float) -> None:
        if self.state not in {MatchState.ARMED, MatchState.READY, MatchState.CREATED}:
            raise RuntimeError(f"Cannot start match from state {self.state.value}")
        self.clock.start(sim_time_s)
        self._transition(MatchState.MATCH_RUNNING)

    def pause(self, sim_time_s: float) -> None:
        if self.state in {MatchState.MATCH_RUNNING, MatchState.MATCH_RESUMED}:
            self.clock.pause(sim_time_s)
            self._transition(MatchState.MATCH_PAUSED)

    def resume(self, sim_time_s: float) -> None:
        if self.state == MatchState.MATCH_PAUSED:
            self.clock.resume(sim_time_s)
            self._transition(MatchState.MATCH_RESUMED)

    def update_clock(self, sim_time_s: float) -> MatchState:
        if self.state in {MatchState.MATCH_RUNNING, MatchState.MATCH_RESUMED}:
            self.clock.step(sim_time_s)
            if self.clock.timed_out:
                self.clock.stop(sim_time_s)
                self._transition(MatchState.MATCH_COMPLETED)
        return self.state

    def end(self, sim_time_s: float) -> None:
        self.clock.stop(sim_time_s)
        self._transition(MatchState.MATCH_COMPLETED)

    def abort(self, sim_time_s: float, reason: str = "Match aborted") -> None:
        self.clock.stop(sim_time_s)
        self.abort_reason = reason
        self._transition(MatchState.ABORTED)

    @property
    def is_active(self) -> bool:
        return self.state in {MatchState.MATCH_RUNNING, MatchState.MATCH_RESUMED}
