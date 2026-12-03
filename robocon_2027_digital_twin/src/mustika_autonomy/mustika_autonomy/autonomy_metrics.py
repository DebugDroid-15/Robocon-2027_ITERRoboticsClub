"""Mission metrics collector for autonomy validation and regression benchmarking."""

from dataclasses import dataclass
import math


@dataclass
class AutonomyMetrics:
    robot_id: str
    mission_name: str
    start_time_s: float = 0.0
    end_time_s: float = 0.0
    path_length_m: float = 0.0
    min_clearance_m: float = float("inf")
    recovery_count: int = 0
    replan_count: int = 0
    estop_triggered: bool = False
    outcome: str = "IN_PROGRESS"

    def record_step(self, prev_xy: tuple[float, float], curr_xy: tuple[float, float], clearance_m: float) -> None:
        self.path_length_m += math.hypot(curr_xy[0] - prev_xy[0], curr_xy[1] - prev_xy[1])
        if clearance_m < self.min_clearance_m:
            self.min_clearance_m = clearance_m

    def finish(self, end_time_s: float, outcome: str, recovery_count: int = 0, replan_count: int = 0, estop_triggered: bool = False) -> None:
        self.end_time_s = end_time_s
        self.outcome = outcome
        self.recovery_count = recovery_count
        self.replan_count = replan_count
        self.estop_triggered = estop_triggered

    @property
    def duration_s(self) -> float:
        return max(0.0, self.end_time_s - self.start_time_s)
