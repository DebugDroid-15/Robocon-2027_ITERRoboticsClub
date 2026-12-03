import math
import numpy as np
import pytest

from mustika_engineering.pneumatics import (
    absolute_to_gauge_pa,
    check_pneumatic_ceiling,
    cylinder_extension_force_n,
    cylinder_retraction_force_n,
    gauge_to_absolute_pa,
    piston_area_m2,
    rod_annular_area_m2,
)
from mustika_engineering.vacuum import (
    circular_cup_area_m2,
    estimate_vacuum_grip,
    isothermal_pressure_decay_pa,
    vacuum_safety_factor,
)
from mustika_engineering.stability import (
    analyze_incline_climb,
    compute_com_2d,
    compute_com_3d,
    static_stability_margin_m,
    tipping_moment_n_m,
)


def test_pneumatics_hand_calculated() -> None:
    # 16 mm bore, 6 mm rod, 4 bar (400,000 Pa) gauge
    a_p = piston_area_m2(0.016)
    a_a = rod_annular_area_m2(0.016, 0.006)
    assert math.isclose(a_p, math.pi * 0.008**2, rel_tol=1e-12)
    assert math.isclose(a_a, math.pi * (0.008**2 - 0.003**2), rel_tol=1e-12)
    f_ext = cylinder_extension_force_n(400000.0, 0.016, efficiency=1.0)
    f_ret = cylinder_retraction_force_n(400000.0, 0.016, 0.006, efficiency=1.0)
    assert math.isclose(f_ext, 400000.0 * a_p, rel_tol=1e-12)
    assert f_ret < f_ext
    assert check_pneumatic_ceiling(600000.0) is True
    assert check_pneumatic_ceiling(600001.0) is False
    assert math.isclose(absolute_to_gauge_pa(gauge_to_absolute_pa(200000.0)), 200000.0, abs_tol=1e-9)


def test_vacuum_calculations() -> None:
    # 4x 38 mm cups, delta_P = 50,000 Pa, eta = 0.6
    area_one = circular_cup_area_m2(0.038)
    est = estimate_vacuum_grip(4, 0.038, 50000.0, 0.6)
    expected_ideal = 4.0 * 50000.0 * area_one
    assert math.isclose(est.ideal_theoretical_force_n, expected_ideal, rel_tol=1e-12)
    assert math.isclose(est.efficiency_adjusted_estimate_n, 0.6 * expected_ideal, rel_tol=1e-12)
    assert est.measured_gripping_force_n is None
    assert math.isclose(vacuum_safety_factor(100.0, 25.0), 4.0, rel_tol=1e-12)
    assert isothermal_pressure_decay_pa(50000.0, 0.0, 10.0) == 50000.0
    with pytest.raises(ValueError):
        estimate_vacuum_grip(4, 0.038, 120000.0, 0.6)  # > 1 atm


def test_stability_and_climbing() -> None:
    com2 = compute_com_2d([2.0, 2.0], [[0.0, 0.0], [1.0, 0.0]])
    assert np.allclose(com2, [0.5, 0.0], atol=1e-12)
    com3 = compute_com_3d([1.0, 3.0], [[0.0, 0.0, 0.0], [0.0, 0.0, 4.0]])
    assert np.allclose(com3, [0.0, 0.0, 3.0], atol=1e-12)

    poly = [(-0.3, -0.3), (0.3, -0.3), (0.3, 0.3), (-0.3, 0.3)]
    assert math.isclose(static_stability_margin_m((0.0, 0.0), poly), 0.3, abs_tol=1e-12)
    assert math.isclose(static_stability_margin_m((0.5, 0.0), poly), -0.2, abs_tol=1e-12)
    assert tipping_moment_n_m(10.0, -0.2) < 0.0

    climb = analyze_incline_climb(mass_kg=20.0, incline_rad=math.radians(15.0), mu_static=0.6, wheel_radius_m=0.05)
    assert climb.traction_feasible is True
