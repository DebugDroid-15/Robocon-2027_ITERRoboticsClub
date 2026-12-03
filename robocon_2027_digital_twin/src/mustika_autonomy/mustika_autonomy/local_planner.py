"""Dynamic Window Approach (DWA) local planner with obstacle clearance and accel limits."""

import math
from .costmap import Costmap2D


class DWALocalPlanner:
    """Evaluates velocity candidates within dynamic acceleration window and checks costmap clearance."""

    def __init__(
        self,
        max_vx_m_s: float = 1.0,
        max_wz_rad_s: float = 1.5,
        max_accel_m_s2: float = 1.5,
        horizon_s: float = 0.6,
        dt_s: float = 0.1,
    ) -> None:
        self.max_vx = max_vx_m_s
        self.max_wz = max_wz_rad_s
        self.max_accel = max_accel_m_s2
        self.horizon_s = horizon_s
        self.dt_s = dt_s

    def compute_velocity(
        self,
        pose_xyyaw: tuple[float, float, float],
        current_vx_m_s: float,
        target_xy_m: tuple[float, float],
        costmap: Costmap2D,
    ) -> tuple[float, float, float] | None:
        """Return safe (vx, vy, wz) or None if no collision-free trajectory exists."""
        x, y, yaw = pose_xyyaw
        best_score = -float("inf")
        best_cmd: tuple[float, float, float] | None = None

        dv = self.max_accel * self.dt_s
        v_min = max(0.0, current_vx_m_s - dv)
        v_max = min(self.max_vx, current_vx_m_s + dv)

        v_samples = [v_min + (v_max - v_min) * i / 4.0 for i in range(5)]
        w_samples = [-self.max_wz + (2.0 * self.max_wz) * i / 8.0 for i in range(9)]

        for vx in v_samples:
            for wz in w_samples:
                px, py, pyaw = x, y, yaw
                safe = True
                steps = int(round(self.horizon_s / self.dt_s))
                for _ in range(steps):
                    px += vx * math.cos(pyaw) * self.dt_s
                    py += vx * math.sin(pyaw) * self.dt_s
                    pyaw += wz * self.dt_s
                    if not costmap.is_free_world(px, py):
                        safe = False
                        break
                if not safe:
                    continue
                dist_to_target = math.hypot(target_xy_m[0] - px, target_xy_m[1] - py)
                score = -dist_to_target + 0.1 * vx
                if score > best_score:
                    best_score = score
                    best_cmd = (vx, 0.0, wz)

        return best_cmd
