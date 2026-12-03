"""A* global path planner on Costmap2D with path simplification."""

import heapq
import math
from .costmap import Costmap2D


class PlanningError(RuntimeError):
    """Raised when start/goal is invalid or unreachable."""


def _simplify_path(pts: list[tuple[float, float]], eps: float = 1e-4) -> list[tuple[float, float]]:
    if len(pts) <= 2:
        return pts
    out = [pts[0]]
    for i in range(1, len(pts) - 1):
        dx1, dy1 = pts[i][0] - out[-1][0], pts[i][1] - out[-1][1]
        dx2, dy2 = pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]
        if abs(dx1 * dy2 - dy1 * dx2) > eps:
            out.append(pts[i])
    out.append(pts[-1])
    return out


class AStarGlobalPlanner:
    """8-connected A* planner on Costmap2D."""

    _DIRS = [
        (-1, 0, 1.0), (1, 0, 1.0), (0, -1, 1.0), (0, 1, 1.0),
        (-1, -1, math.sqrt(2.0)), (-1, 1, math.sqrt(2.0)),
        (1, -1, math.sqrt(2.0)), (1, 1, math.sqrt(2.0)),
    ]

    def plan(
        self,
        costmap: Costmap2D,
        start_xy_m: tuple[float, float],
        goal_xy_m: tuple[float, float],
        simplify: bool = True,
    ) -> tuple[list[tuple[float, float]], float]:
        sr, sc = costmap.occ.world_to_grid(*start_xy_m)
        gr, gc = costmap.occ.world_to_grid(*goal_xy_m)
        if not costmap.occ.in_bounds(sr, sc) or costmap.inflated[sr, sc]:
            raise PlanningError(f"Start {start_xy_m} is out of bounds or in collision")
        if not costmap.occ.in_bounds(gr, gc) or costmap.inflated[gr, gc]:
            raise PlanningError(f"Goal {goal_xy_m} is out of bounds or in collision")

        pq: list[tuple[float, int, int]] = [(0.0, sr, sc)]
        came_from: dict[tuple[int, int], tuple[int, int] | None] = {(sr, sc): None}
        g_score: dict[tuple[int, int], float] = {(sr, sc): 0.0}

        while pq:
            _, r, c = heapq.heappop(pq)
            if (r, c) == (gr, gc):
                cells = []
                cur: tuple[int, int] | None = (gr, gc)
                while cur is not None:
                    cells.append(cur)
                    cur = came_from[cur]
                cells.reverse()
                path = [costmap.occ.grid_to_world(cr, cc) for cr, cc in cells]
                if simplify:
                    path = _simplify_path(path)
                return path, g_score[(gr, gc)] * costmap.occ.resolution_m

            for dr, dc, step_cost in self._DIRS:
                nr, nc = r + dr, c + dc
                if not costmap.occ.in_bounds(nr, nc) or costmap.inflated[nr, nc]:
                    continue
                tentative_g = g_score[(r, c)] + step_cost
                if tentative_g < g_score.get((nr, nc), float("inf")):
                    came_from[(nr, nc)] = (r, c)
                    g_score[(nr, nc)] = tentative_g
                    h = math.hypot(gr - nr, gc - nc)
                    heapq.heappush(pq, (tentative_g + h, nr, nc))

        raise PlanningError(f"No collision-free path from {start_xy_m} to {goal_xy_m}")
