from pathlib import Path
import sys
import math
import pytest

PKG_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PKG_DIR))

from mustika_physics.bench_manager import BenchManager
from mustika_physics.metrics import compute_displacement_m, compute_real_time_factor, compute_wheel_slip_ratio
from mustika_physics.validation import validate_all_configs, validate_all_worlds


def test_all_physics_configs_and_provenance_valid() -> None:
    validated = validate_all_configs(PKG_DIR)
    assert len(validated) == 9


def test_all_eight_bench_worlds_and_scenarios_valid() -> None:
    worlds = validate_all_worlds(PKG_DIR)
    assert len(worlds) == 8
    mgr = BenchManager(PKG_DIR)
    benches = mgr.list_benches()
    assert len(benches) == 8
    for b in benches:
        assert mgr.get_world_path(b).exists()
        scen = mgr.get_scenario(b)
        assert scen["bench_id"] == b
        assert scen["fidelity_tier"] == "TIER_1_SYNTHETIC_FIXTURE"


def test_contact_and_slip_metrics() -> None:
    assert math.isclose(compute_wheel_slip_ratio(0.5, 10.0, 0.05), 0.0, abs_tol=1e-12)
    assert math.isclose(compute_wheel_slip_ratio(0.0, 10.0, 0.05), 1.0, abs_tol=1e-12)
    assert math.isclose(compute_displacement_m((0.0, 0.0, 0.0), (3.0, 4.0, 0.0)), 5.0, abs_tol=1e-12)
    assert math.isclose(compute_real_time_factor(0.5, 0.25), 2.0, abs_tol=1e-12)
    with pytest.raises(ValueError):
        compute_real_time_factor(0.5, 0.0)
