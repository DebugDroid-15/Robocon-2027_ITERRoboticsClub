"""2D OccupancyGrid with FREE, OCCUPIED, UNKNOWN, and RESTRICTED states (CP5 arena)."""

from enum import IntEnum
import math
import numpy as np


class CellState(IntEnum):
    FREE = 0
    UNKNOWN = 1
    RESTRICTED = 2
    OCCUPIED = 3


class OccupancyGrid2D:
    """World-centered 2D occupancy grid in arena_world frame (SI metres)."""

    def __init__(self, width_m: float = 11.0, height_m: float = 11.0, resolution_m: float = 0.10) -> None:
        self.width_m = width_m
        self.height_m = height_m
        self.resolution_m = resolution_m
        self.cols = int(round(width_m / resolution_m))
        self.rows = int(round(height_m / resolution_m))
        self.origin_x_m = -width_m / 2.0
        self.origin_y_m = -height_m / 2.0
        self.grid = np.full((self.rows, self.cols), CellState.FREE, dtype=np.int8)

    def world_to_grid(self, x_m: float, y_m: float) -> tuple[int, int]:
        col = int(math.floor((x_m - self.origin_x_m) / self.resolution_m))
        row = int(math.floor((y_m - self.origin_y_m) / self.resolution_m))
        return row, col

    def grid_to_world(self, row: int, col: int) -> tuple[float, float]:
        x = self.origin_x_m + (col + 0.5) * self.resolution_m
        y = self.origin_y_m + (row + 0.5) * self.resolution_m
        return x, y

    def in_bounds(self, row: int, col: int) -> bool:
        return 0 <= row < self.rows and 0 <= col < self.cols

    def set_rect(self, cx_m: float, cy_m: float, sx_m: float, sy_m: float, state: CellState) -> None:
        r0, c0 = self.world_to_grid(cx_m - sx_m / 2.0, cy_m - sy_m / 2.0)
        r1, c1 = self.world_to_grid(cx_m + sx_m / 2.0, cy_m + sy_m / 2.0)
        r0, r1 = max(0, r0), min(self.rows - 1, r1)
        c0, c1 = max(0, c0), min(self.cols - 1, c1)
        self.grid[r0 : r1 + 1, c0 : c1 + 1] = state

    def mark_arena_boundaries(self, wall_cells: int = 1) -> None:
        self.grid[:wall_cells, :] = CellState.OCCUPIED
        self.grid[-wall_cells:, :] = CellState.OCCUPIED
        self.grid[:, :wall_cells] = CellState.OCCUPIED
        self.grid[:, -wall_cells:] = CellState.OCCUPIED
