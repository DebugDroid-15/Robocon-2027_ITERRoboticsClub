"""Static tipping margin and tipping moment calculations."""

from typing import Sequence
from .support_polygon import is_point_in_polygon_2d, distance_to_polygon_edge_2d
from ..constants import STANDARD_GRAVITY_M_S2
from ..units import require_finite, require_positive


def static_stability_margin_m(
    com_proj_xy_m: tuple[float, float],
    support_polygon_xy_m: Sequence[tuple[float, float]],
) -> float:
    """
    Signed static stability margin [m]:
      > 0 if projected CoM is inside support polygon,
      < 0 if projected CoM is outside support polygon.
    """
    d = distance_to_polygon_edge_2d(com_proj_xy_m, support_polygon_xy_m)
    return d if is_point_in_polygon_2d(com_proj_xy_m, support_polygon_xy_m) else -d


def tipping_moment_n_m(
    mass_kg: float,
    signed_margin_m: float,
    g_m_s2: float = STANDARD_GRAVITY_M_S2,
) -> float:
    """
    Restoring/tipping moment M = m * g * margin [N*m].
    Positive = restoring (stable); negative = overturning (tipping).
    """
    m = require_positive(mass_kg, "mass_kg")
    d = require_finite(signed_margin_m, "signed_margin_m")
    g = require_positive(g_m_s2, "g_m_s2")
    return m * g * d
