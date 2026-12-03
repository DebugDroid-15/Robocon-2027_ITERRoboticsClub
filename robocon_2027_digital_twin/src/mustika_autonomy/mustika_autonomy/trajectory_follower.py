"""Waypoint progression and trajectory following controller."""

import math
from .costmap import Costmap2D
from .local_planner import DWALocalPlanner


class TrajectoryFollower:
    """Follows a global waypoint path using DWALocalPlanner with timeout and deviation checks."""

    def __init__(
        self,
        local_planner: DWALocalPlanner,
        goal_tolerance_m: float = 0.15,
        max_deviation_m: float = 1.0,
    ) -> None:
        self.local_planner = local_planner
        self.goal_tolerance_m = goal_tolerance_m
        self.max_deviation_m = max_deviation_m
        self.wp_idx = 0

    def step(
        self,
        pose_xyyaw: tuple[float, float, float],
        current_vx_m_s: float,
        path: list[tuple[float, float]],
        costmap: Costmap2D,
    ) -> tuple[str, tuple[float, float, float]]:
        """Returns (status, (vx, vy, wz)) where status in {'MOVING', 'REACHED', 'BLOCKED', 'DEVIATED'}."""
        if not path:
            return "BLOCKED", (0.0, 0.0, 0.0)
        while self.wp_idx < len(path) - 1:
            if math.hypot(path[self.wp_idx][0] - pose_xyyaw[0], path[self.wp_idx][1] - pose_xyyaw[1]) <= self.goal_tolerance_m:
                self.wp_idx += 1
            else:
                break

        target = path[self.wp_idx]
        dist = math.hypot(target[0] - pose_xyyaw[0], target[1] - pose_xyyaw[1])
        if self.wp_idx == len(path) - 1 and dist <= self.goal_tolerance_m:
            return "REACHED", (0.0, 0.0, 0.0)
        if self.wp_idx > 0:
            p0 = path[self.wp_idx - 1]
            dx, dy = target[0] - p0[0], target[1] - p0[1]
            seg_len = math.hypot(dx, dy)
            if seg_len > 1e-6:
                cross_track = abs(dx * (p0[1] - pose_xyyaw[1]) - (p0[0] - pose_xyyaw[0]) * dy) / seg_len
                if cross_track > self.max_deviation_m:
                    return "DEVIATED", (0.0, 0.0, 0.0)

        cmd = self.local_planner.compute_velocity(pose_xyyaw, current_vx_m_s, target, costmap)
        if cmd is None:
            return "BLOCKED", (0.0, 0.0, 0.0)
        return "MOVING", cmd
