import math
import pytest

from mustika_engineering.dynamics import (
    kinetic_energy_j,
    newton_second_law_force_n,
    potential_energy_j,
    stopping_distance_m,
    torque_from_force_n_m,
)
from mustika_engineering.mechanisms import (
    belt_linear_velocity_m_s,
    elevator_holding_force_n,
    elevator_lifting_force_n,
    elevator_lifting_power_w,
    jaw_force_from_actuator_n,
    pulley_mechanical_advantage,
    pulley_output_force_n,
    telescopic_kinematics,
)
from mustika_engineering.provenance import UnresolvedParameterError


def test_dynamics_hand_calculated() -> None:
    assert math.isclose(newton_second_law_force_n(10.0, 2.5), 25.0, rel_tol=1e-12)
    assert math.isclose(torque_from_force_n_m(40.0, 0.15), 6.0, rel_tol=1e-12)
    assert math.isclose(kinetic_energy_j(4.0, 3.0), 18.0, rel_tol=1e-12)
    assert math.isclose(potential_energy_j(2.0, 0.5, g_m_s2=10.0), 10.0, rel_tol=1e-12)
    # s = 2.0 * 0.1 + 2.0^2 / (2 * 4.0) = 0.2 + 0.5 = 0.7 m
    assert math.isclose(stopping_distance_m(2.0, 0.1, 4.0), 0.7, rel_tol=1e-12)


def test_mechanisms_and_elevator() -> None:
    assert math.isclose(belt_linear_velocity_m_s(10.0, 0.02), 0.2, rel_tol=1e-12)
    assert math.isclose(pulley_mechanical_advantage(2, efficiency=0.9), 1.8, rel_tol=1e-12)
    assert math.isclose(pulley_output_force_n(100.0, 2, efficiency=0.9), 180.0, rel_tol=1e-12)

    # 10 kg mass, a=2 m/s^2, g=9.80665, friction=5 N -> F = 10*(11.80665) + 5 = 123.0665 N
    f_lift = elevator_lifting_force_n(10.0, accel_up_m_s2=2.0, friction_n=5.0)
    assert math.isclose(f_lift, 123.0665, rel_tol=1e-12)
    assert math.isclose(elevator_holding_force_n(10.0), 98.0665, rel_tol=1e-12)
    assert math.isclose(elevator_lifting_power_w(100.0, 0.5, efficiency=0.8), 62.5, rel_tol=1e-12)

    pos, vel = telescopic_kinematics(0.0, 0.2, 0.0, 2.0, 0.0, 0.3)
    assert pos == 0.3 and vel == 0.0  # Clamped at upper limit

    with pytest.raises(UnresolvedParameterError):
        jaw_force_from_actuator_n(100.0, None)
    assert math.isclose(jaw_force_from_actuator_n(100.0, 2.0, efficiency=0.8), 40.0, rel_tol=1e-12)
