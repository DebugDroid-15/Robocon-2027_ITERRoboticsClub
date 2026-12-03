"""Jaw linkage force conversion (requires explicit linkage ratio; never guesses BR-27 linkage)."""

from ..provenance import UnresolvedParameterError
from ..units import require_non_negative, require_positive, require_unit_interval


def jaw_force_from_actuator_n(
    actuator_force_n: float,
    displacement_ratio_dx_jaw_over_dx_act: float | None,
    efficiency: float = 1.0,
) -> float:
    """
    Compute jaw clamping force via virtual work:
      F_jaw * dx_jaw = eta * F_act * dx_act  =>  F_jaw = eta * F_act / (dx_jaw / dx_act)
    Raises UnresolvedParameterError if displacement_ratio is None.
    """
    if displacement_ratio_dx_jaw_over_dx_act is None:
        raise UnresolvedParameterError(
            "Linkage displacement ratio (dx_jaw / dx_actuator) is unresolved; supply explicit ratio."
        )
    f_act = require_non_negative(actuator_force_n, "actuator_force_n")
    ratio = require_positive(displacement_ratio_dx_jaw_over_dx_act, "displacement_ratio")
    eta = require_unit_interval(efficiency, "efficiency")
    return (eta * f_act) / ratio
