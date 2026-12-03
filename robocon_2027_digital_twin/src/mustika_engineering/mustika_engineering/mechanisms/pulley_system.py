"""Pulley / reeving mechanical advantage calculations."""

from ..units import require_finite, require_unit_interval


def pulley_mechanical_advantage(supporting_segments: int, efficiency: float = 1.0) -> float:
    """Effective mechanical advantage MA = n_segments * eta."""
    if not isinstance(supporting_segments, int) or supporting_segments < 1:
        raise ValueError(f"supporting_segments must be integer >= 1, got {supporting_segments}")
    eta = require_unit_interval(efficiency, "efficiency")
    return float(supporting_segments) * eta


def pulley_output_force_n(
    input_tension_n: float,
    supporting_segments: int,
    efficiency: float = 1.0,
) -> float:
    """Output lifting force F_out = T_in * n_segments * eta [N]."""
    t_in = require_finite(input_tension_n, "input_tension_n")
    ma = pulley_mechanical_advantage(supporting_segments, efficiency)
    return t_in * ma
