"""Stability, centre-of-mass, support polygon, tipping, and generic climbing mechanics."""

from .centre_of_mass import compute_com_2d, compute_com_3d
from .support_polygon import is_point_in_polygon_2d, distance_to_polygon_edge_2d
from .tipping import static_stability_margin_m, tipping_moment_n_m
from .climbing import InclineClimbAnalysis, analyze_incline_climb

__all__ = [
    "compute_com_2d", "compute_com_3d",
    "is_point_in_polygon_2d", "distance_to_polygon_edge_2d",
    "static_stability_margin_m", "tipping_moment_n_m",
    "InclineClimbAnalysis", "analyze_incline_climb",
]
