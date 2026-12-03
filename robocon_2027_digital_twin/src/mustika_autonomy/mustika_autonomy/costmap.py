"""Layered 2D costmap (static + sensor-derived obstacles + inflation)."""

import math
import numpy as np
from .occupancy_grid import CellState, OccupancyGrid2D


class Costmap2D:
    """2D costmap with configurable robot/inflation radius and unknown-space handling."""

    def __init__(
        self,
        occ_grid: OccupancyGrid2D,
        inflation_radius_m: float = 0.45,
        unknown_traversable: bool = False,
    ) -> None:
        self.occ = occ_grid
        self.inflation_radius_m = inflation_radius_m
        self.unknown_traversable = unknown_traversable
        self.sensor_obstacles: list[tuple[float, float, float]] = []  # (x_m, y_m, radius_m)
        self.inflated = np.zeros_like(occ_grid.grid, dtype=bool)
        self.rebuild()

    def update_from_sensor_obstacles(self, obstacles_xy_r: list[tuple[float, float, float] | tuple[float, float]]) -> None:
        """Update dynamic obstacle layer exclusively from sensor-derived detections."""
        self.sensor_obstacles = [
            (obs[0], obs[1], obs[2]) if len(obs) == 3 else (obs[0], obs[1], 0.10)
            for obs in obstacles_xy_r
        ]
        self.rebuild()

    def rebuild(self) -> None:
        blocked = (self.occ.grid == CellState.OCCUPIED) | (self.occ.grid == CellState.RESTRICTED)
        if not self.unknown_traversable:
            blocked = blocked | (self.occ.grid == CellState.UNKNOWN)

        for ox, oy, orad in self.sensor_obstacles:
            tot_r = orad + self.inflation_radius_m
            r0, c0 = self.occ.world_to_grid(ox - tot_r, oy - tot_r)
            r1, c1 = self.occ.world_to_grid(ox + tot_r, oy + tot_r)
            for r in range(max(0, r0), min(self.occ.rows, r1 + 1)):
                for c in range(max(0, c0), min(self.occ.cols, c1 + 1)):
                    wx, wy = self.occ.grid_to_world(r, c)
                    if math.hypot(wx - ox, wy - oy) <= tot_r:
                        blocked[r, c] = True

        rad_cells = int(math.ceil(self.inflation_radius_m / self.occ.resolution_m))
        infl = blocked.copy()
        if rad_cells > 0:
            occ_rows, occ_cols = np.where((self.occ.grid == CellState.OCCUPIED) | (self.occ.grid == CellState.RESTRICTED))
            for r, c in zip(occ_rows, occ_cols):
                r0, r1 = max(0, r - rad_cells), min(self.occ.rows, r + rad_cells + 1)
                c0, c1 = max(0, c - rad_cells), min(self.occ.cols, c + rad_cells + 1)
                infl[r0:r1, c0:c1] = True
        self.inflated = infl

    def is_free_world(self, x_m: float, y_m: float) -> bool:
        r, c = self.occ.world_to_grid(x_m, y_m)
        if not self.occ.in_bounds(r, c):
            return False
        return not bool(self.inflated[r, c])
