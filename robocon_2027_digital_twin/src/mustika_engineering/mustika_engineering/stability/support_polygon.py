"""2D convex support polygon inclusion and signed edge-margin calculations."""

import math
from typing import Sequence


def _validate_polygon(vertices_xy_m: Sequence[tuple[float, float]]) -> list[tuple[float, float]]:
    if len(vertices_xy_m) < 3:
        raise ValueError("Support polygon must have at least 3 vertices")
    return [(float(x), float(y)) for x, y in vertices_xy_m]


def is_point_in_polygon_2d(point_xy_m: tuple[float, float], vertices_xy_m: Sequence[tuple[float, float]]) -> bool:
    """Ray-casting point-in-polygon check on support plane."""
    poly = _validate_polygon(vertices_xy_m)
    px, py = float(point_xy_m[0]), float(point_xy_m[1])
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if ((y1 > py) != (y2 > py)) and (px < (x2 - x1) * (py - y1) / (y2 - y1) + x1):
            inside = not inside
    return inside


def distance_to_polygon_edge_2d(
    point_xy_m: tuple[float, float],
    vertices_xy_m: Sequence[tuple[float, float]],
) -> float:
    """Minimum Euclidean distance [m] from point to any polygon boundary segment."""
    poly = _validate_polygon(vertices_xy_m)
    px, py = float(point_xy_m[0]), float(point_xy_m[1])
    min_d = float("inf")
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        dx, dy = x2 - x1, y2 - y1
        seg_len2 = dx * dx + dy * dy
        if seg_len2 <= 1e-15:
            d = math.hypot(px - x1, py - y1)
        else:
            t = max(0.0, min(1.0, ((px - x1) * dx + (py - y1) * dy) / seg_len2))
            d = math.hypot(px - (x1 + t * dx), py - (y1 + t * dy))
        min_d = min(min_d, d)
    return min_d
