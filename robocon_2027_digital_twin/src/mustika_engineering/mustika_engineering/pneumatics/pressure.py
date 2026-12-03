"""Gauge and absolute pressure conversions with official 600 kPa ceiling check."""

from ..constants import STANDARD_ATMOSPHERE_PA, ROBOCON_PNEUMATIC_CEILING_PA
from ..units import require_finite, require_non_negative, require_positive


def gauge_to_absolute_pa(gauge_pa: float, ambient_pa: float = STANDARD_ATMOSPHERE_PA) -> float:
    """Convert gauge pressure [Pa] to absolute pressure [Pa]."""
    p_abs = require_finite(gauge_pa, "gauge_pa") + require_positive(ambient_pa, "ambient_pa")
    if p_abs < 0.0:
        raise ValueError(f"Resulting absolute pressure cannot be negative: {p_abs} Pa")
    return p_abs


def absolute_to_gauge_pa(absolute_pa: float, ambient_pa: float = STANDARD_ATMOSPHERE_PA) -> float:
    """Convert absolute pressure [Pa] to gauge pressure [Pa]."""
    return require_non_negative(absolute_pa, "absolute_pa") - require_positive(ambient_pa, "ambient_pa")


def check_pneumatic_ceiling(gauge_pa: float, ceiling_pa: float = ROBOCON_PNEUMATIC_CEILING_PA) -> bool:
    """Return True if gauge pressure [Pa] is within the official 600 kPa (600,000 Pa) ceiling."""
    return require_non_negative(gauge_pa, "gauge_pa") <= require_positive(ceiling_pa, "ceiling_pa")
