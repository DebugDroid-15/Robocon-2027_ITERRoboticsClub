"""SI unit validation and explicit conversion utilities."""

import math


class InvalidUnitError(ValueError):
    """Raised when an unsupported or mismatched unit is supplied."""


class InvalidPhysicalValueError(ValueError):
    """Raised when a physical quantity violates domain constraints (e.g. NaN, negative mass)."""


_CONVERSION_TO_SI: dict[str, tuple[str, float]] = {
    "m": ("length", 1.0),
    "mm": ("length", 1e-3),
    "cm": ("length", 1e-2),
    "rad": ("angle", 1.0),
    "deg": ("angle", math.pi / 180.0),
    "rad/s": ("angular_velocity", 1.0),
    "rpm": ("angular_velocity", (2.0 * math.pi) / 60.0),
    "Pa": ("pressure", 1.0),
    "kPa": ("pressure", 1e3),
    "bar": ("pressure", 1e5),
    "kg": ("mass", 1.0),
    "g": ("mass", 1e-3),
    "s": ("time", 1.0),
    "ms": ("time", 1e-3),
}


def require_finite(value: float, name: str = "value") -> float:
    """Validate that a numeric input is finite."""
    val = float(value)
    if not math.isfinite(val):
        raise InvalidPhysicalValueError(f"{name} must be finite, got {value}")
    return val


def require_positive(value: float, name: str = "value") -> float:
    """Validate that a numeric input is strictly positive (> 0)."""
    val = require_finite(value, name)
    if val <= 0.0:
        raise InvalidPhysicalValueError(f"{name} must be > 0, got {val}")
    return val


def require_non_negative(value: float, name: str = "value") -> float:
    """Validate that a numeric input is non-negative (>= 0)."""
    val = require_finite(value, name)
    if val < 0.0:
        raise InvalidPhysicalValueError(f"{name} must be >= 0, got {val}")
    return val


def require_unit_interval(value: float, name: str = "efficiency") -> float:
    """Validate that a dimensionless ratio/efficiency is in (0, 1]."""
    val = require_finite(value, name)
    if val <= 0.0 or val > 1.0:
        raise InvalidPhysicalValueError(f"{name} must be in (0, 1], got {val}")
    return val


def convert_unit(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a finite scalar value between compatible units."""
    val = require_finite(value, "value")
    if from_unit not in _CONVERSION_TO_SI:
        raise InvalidUnitError(f"Unsupported source unit: {from_unit}")
    if to_unit not in _CONVERSION_TO_SI:
        raise InvalidUnitError(f"Unsupported target unit: {to_unit}")
    dim_from, scale_from = _CONVERSION_TO_SI[from_unit]
    dim_to, scale_to = _CONVERSION_TO_SI[to_unit]
    if dim_from != dim_to:
        raise InvalidUnitError(f"Incompatible dimensions: {from_unit} ({dim_from}) vs {to_unit} ({dim_to})")
    return (val * scale_from) / scale_to


def mm_to_m(length_mm: float) -> float:
    """Convert millimetres [mm] to metres [m]."""
    return require_finite(length_mm, "length_mm") * 1e-3


def m_to_mm(length_m: float) -> float:
    """Convert metres [m] to millimetres [mm]."""
    return require_finite(length_m, "length_m") * 1e3


def deg_to_rad(angle_deg: float) -> float:
    """Convert degrees [deg] to radians [rad]."""
    return math.radians(require_finite(angle_deg, "angle_deg"))


def rad_to_deg(angle_rad: float) -> float:
    """Convert radians [rad] to degrees [deg]."""
    return math.degrees(require_finite(angle_rad, "angle_rad"))


def rpm_to_rad_s(speed_rpm: float) -> float:
    """Convert revolutions per minute [rpm] to [rad/s]."""
    return require_finite(speed_rpm, "speed_rpm") * (2.0 * math.pi / 60.0)


def rad_s_to_rpm(omega_rad_s: float) -> float:
    """Convert angular velocity [rad/s] to [rpm]."""
    return require_finite(omega_rad_s, "omega_rad_s") * (60.0 / (2.0 * math.pi))


def bar_to_pa(pressure_bar: float) -> float:
    """Convert bar [bar] to pascals [Pa]."""
    return require_finite(pressure_bar, "pressure_bar") * 1e5


def pa_to_bar(pressure_pa: float) -> float:
    """Convert pascals [Pa] to bar [bar]."""
    return require_finite(pressure_pa, "pressure_pa") * 1e-5
