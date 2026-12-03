"""First-order vacuum chamber leakage and seal-loss decay helper."""

import math
from ..units import require_non_negative, require_positive


def isothermal_pressure_decay_pa(
    initial_vacuum_diff_pa: float,
    leak_conductance_s_inv: float,
    elapsed_s: float,
) -> float:
    """
    Exponential vacuum differential decay under constant leak rate:
      delta_P(t) = delta_P(0) * exp(-k * t) [Pa]
    """
    dp0 = require_non_negative(initial_vacuum_diff_pa, "initial_vacuum_diff_pa")
    k = require_non_negative(leak_conductance_s_inv, "leak_conductance_s_inv")
    t = require_non_negative(elapsed_s, "elapsed_s")
    return dp0 * math.exp(-k * t)
