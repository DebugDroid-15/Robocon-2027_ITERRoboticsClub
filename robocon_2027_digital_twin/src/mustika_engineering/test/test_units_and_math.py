import math
import numpy as np
import pytest

from mustika_engineering.units import (
    InvalidPhysicalValueError,
    InvalidUnitError,
    bar_to_pa,
    convert_unit,
    deg_to_rad,
    mm_to_m,
    pa_to_bar,
    rad_s_to_rpm,
    rad_to_deg,
    require_positive,
    rpm_to_rad_s,
)
from mustika_engineering.mathematics import (
    FrameRegistry,
    compose_transforms,
    invert_transform,
    make_transform,
    matrix_to_quaternion,
    matrix_to_rpy,
    pseudoinverse,
    quaternion_normalize,
    quaternion_to_matrix,
    rpy_to_matrix,
    safe_solve,
    transform_point,
    validate_rotation_matrix,
)
from mustika_engineering.mathematics.matrices import SingularConfigurationError


def test_unit_conversions_and_rejections() -> None:
    assert math.isclose(mm_to_m(690.0), 0.690, rel_tol=1e-12)
    assert math.isclose(deg_to_rad(180.0), math.pi, rel_tol=1e-12)
    assert math.isclose(rad_to_deg(math.pi / 2.0), 90.0, rel_tol=1e-12)
    assert math.isclose(rpm_to_rad_s(60.0), 2.0 * math.pi, rel_tol=1e-12)
    assert math.isclose(rad_s_to_rpm(2.0 * math.pi), 60.0, rel_tol=1e-12)
    assert math.isclose(bar_to_pa(6.0), 600000.0, rel_tol=1e-12)
    assert math.isclose(pa_to_bar(100000.0), 1.0, rel_tol=1e-12)
    assert math.isclose(convert_unit(152.0, "mm", "m"), 0.152, rel_tol=1e-12)

    with pytest.raises(InvalidUnitError):
        convert_unit(1.0, "inch", "m")
    with pytest.raises(InvalidUnitError):
        convert_unit(1.0, "mm", "kg")
    with pytest.raises(InvalidPhysicalValueError):
        require_positive(0.0, "mass_kg")
    with pytest.raises(InvalidPhysicalValueError):
        require_positive(float("nan"), "mass_kg")


def test_rotations_and_se3_transforms() -> None:
    # 90 deg yaw about Z: (1, 0, 0) -> (0, 1, 0)
    r_z90 = rpy_to_matrix(0.0, 0.0, math.pi / 2.0)
    validate_rotation_matrix(r_z90)
    t_ab = make_transform(r_z90, [1.0, 2.0, 0.0])
    p_b = np.array([1.0, 0.0, 0.5])
    # Hand calc: Rz(90)*[1,0,0.5] + [1,2,0] = [0,1,0.5] + [1,2,0] = [1, 3, 0.5]
    p_a = transform_point(t_ab, p_b)
    assert np.allclose(p_a, [1.0, 3.0, 0.5], atol=1e-12)

    t_ba = invert_transform(t_ab)
    assert np.allclose(compose_transforms(t_ab, t_ba), np.eye(4), atol=1e-12)
    assert np.allclose(transform_point(t_ba, p_a), p_b, atol=1e-12)

    # RPY <-> Matrix <-> Quaternion round trip
    r = rpy_to_matrix(0.2, -0.35, 1.1)
    q = matrix_to_quaternion(r)
    assert math.isclose(float(np.linalg.norm(q)), 1.0, abs_tol=1e-12)
    assert np.allclose(quaternion_to_matrix(q), r, atol=1e-12)
    assert np.allclose(matrix_to_rpy(r), [0.2, -0.35, 1.1], atol=1e-12)
    assert np.allclose(quaternion_normalize([0.0, 0.0, 0.0, 2.0]), [0.0, 0.0, 0.0, 1.0], atol=1e-12)


def test_frame_registry_and_singular_matrices() -> None:
    reg = FrameRegistry()
    reg.register("world", "a", make_transform(np.eye(3), [1.0, 0.0, 0.0]))
    reg.register("a", "b", make_transform(np.eye(3), [0.0, 2.0, 0.0]))
    t_wb = reg.get_transform("world", "b")
    assert np.allclose(t_wb[:3, 3], [1.0, 2.0, 0.0], atol=1e-12)

    with pytest.raises(SingularConfigurationError):
        safe_solve([[1.0, 2.0], [2.0, 4.0]], [1.0, 2.0])
    with pytest.raises(SingularConfigurationError):
        pseudoinverse([[1.0, 0.0], [2.0, 0.0]], min_rank=2)
