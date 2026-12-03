"""Deterministic simulation-time match clock (independent of wall clock)."""


class MatchClock:
    """Tracks match elapsed and remaining simulation time with pause/resume/timeout."""

    def __init__(self, duration_s: float = 120.0) -> None:
        if duration_s <= 0.0:
            raise ValueError("Match duration_s must be positive")
        self.duration_s = float(duration_s)
        self.elapsed_s: float = 0.0
        self.running: bool = False
        self.paused: bool = False
        self.last_sim_time_s: float | None = None

    def start(self, sim_time_s: float) -> None:
        self.running = True
        self.paused = False
        self.last_sim_time_s = sim_time_s

    def pause(self, sim_time_s: float) -> None:
        self.step(sim_time_s)
        self.paused = True

    def resume(self, sim_time_s: float) -> None:
        self.paused = False
        self.last_sim_time_s = sim_time_s

    def stop(self, sim_time_s: float) -> None:
        self.step(sim_time_s)
        self.running = False
        self.paused = False

    def step(self, sim_time_s: float) -> float:
        if self.running and not self.paused and self.last_sim_time_s is not None:
            dt = max(0.0, sim_time_s - self.last_sim_time_s)
            self.elapsed_s = min(self.duration_s, self.elapsed_s + dt)
        self.last_sim_time_s = sim_time_s
        return self.elapsed_s

    @property
    def remaining_s(self) -> float:
        return max(0.0, self.duration_s - self.elapsed_s)

    @property
    def timed_out(self) -> bool:
        return self.elapsed_s >= self.duration_s
