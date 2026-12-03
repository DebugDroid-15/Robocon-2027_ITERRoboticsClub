import math
import numpy as np
import pytest

from mustika_engineering.kinematics import (
    JointSpec,
    MecanumDriveKinematics,
    OmniDriveKinematics,
    OmniWheelConfig,
    SerialChainKinematics,
)
from mustika_engineering.mathematics.matrices import SingularConfigurationError


def test_synthetic_omni_drive_kinematics_round_trip() -> None:
    # Synthetic fixture: R_layout = 0.28 m, r_wheel = 0.0381 m (not verified BR-27 CAD)
    omni = OmniDriveKinematics.synthetic_symmetric_diagonal(layout_radius_m=0.28, wheel_radius_m=0.0381)
    assert omni.jacobian.shape == (4, 3)

    # Pure forward vx = 1.0 m/s:
    # t_FL = (-1/sqrt(2), +1/sqrt(2)), so omega_FL = (-1/sqrt(2)) / 0.0381 = -18.55925 rad/s
    # t_FR = (+1/sqrt(2), +1/sqrt(2)), so omega_FR = (+1/sqrt(2)) / 0.0381 = +18.55925 rad/s
    w_fwd = omni.inverse_kinematics(1.0, 0.0, 0.0)
    expected_mag = (1.0 / math.sqrt(2.0)) / 0.0381
    assert np.allclose(w_fwd, [-expected_mag, expected_mag, -expected_mag, expected_mag], rtol=1e-9)

    for twist in [(1.0, 0.0, 0.0), (0.0, 0.8, 0.0), (0.5, -0.5, 1.2), (0.0, 0.0, -2.0)]:
        w = omni.inverse_kinematics(*twist)
        rec = omni.forward_kinematics(w)
        assert np.allclose(rec, twist, atol=1e-9)


def test_singular_omni_configuration_rejected() -> None:
    # All wheels pointing along +X -> rank 2 (cannot strafe in Y)
    bad_wheels = [
        OmniWheelConfig("FL", (+0.2, +0.2), (1.0, 0.0), 0.05),
        OmniWheelConfig("FR", (+0.2, -0.2), (1.0, 0.0), 0.05),
        OmniWheelConfig("RL", (-0.2, +0.2), (1.0, 0.0), 0.05),
        OmniWheelConfig("RR", (-0.2, -0.2), (1.0, 0.0), 0.05),
    ]
    with pytest.raises(SingularConfigurationError):
        OmniDriveKinematics(bad_wheels)


def test_synthetic_mecanum_kinematics_hand_calc() -> None:
    # Synthetic rectangular mecanum: L=0.354 m, W=0.600 m, R=0.076 m (not calibrated TR-27)
    mec = MecanumDriveKinematics.from_dimensions(wheelbase_m=0.354, track_width_m=0.600, wheel_radius_m=0.076)
    # Pure forward vx = 0.76 m/s -> all 4 wheels = 0.76 / 0.076 = 10.0 rad/s
    assert np.allclose(mec.inverse_kinematics(0.76, 0.0, 0.0), [10.0, 10.0, 10.0, 10.0], atol=1e-12)
    # Pure strafe vy = 0.76 m/s -> FL=-10, FR=+10, RL=+10, RR=-10
    assert np.allclose(mec.inverse_kinematics(0.0, 0.76, 0.0), [-10.0, 10.0, 10.0, -10.0], atol=1e-12)
    # Mixed twist round trip
    twist = (0.4, -0.25, 0.9)
    assert np.allclose(mec.forward_kinematics(mec.inverse_kinematics(*twist)), twist, atol=1e-9)


def test_serial_chain_manipulator_fk() -> None:
    chain = SerialChainKinematics([
        JointSpec("lift", "prismatic", (0.0, 0.0, 0.1), (0.0, 0.0, 0.0), (0.0, 0.0, 1.0), 0.0, 0.5),
        JointSpec("wrist", "revolute", (0.2, 0.0, 0.0), (0.0, 0.0, 0.0), (0.0, 0.0, 1.0), 0.0, math.pi),
    ])
    t = chain.forward_kinematics([0.3, math.pi / 2.0])
    assert np.allclose(t[:3, 3], [0.2, 0.0, 0.4], atol=1e-12)
    with pytest.raises(ValueError):
        chain.forward_kinematics([0.6, 0.0])
