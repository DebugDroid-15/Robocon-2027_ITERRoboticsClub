import pytest

from mustika_engineering.provenance import UnresolvedParameterError
from mustika_engineering.robot_models import BR27Model, TR27Model


def test_br27_model_status_and_unresolved_guards() -> None:
    br = BR27Model()
    status = br.get_model_status()
    assert status["robot_id"] == "br"
    assert "BR_PHYSICAL_MASS_KG" in status["unresolved_parameters"]

    with pytest.raises(UnresolvedParameterError):
        br.get_physical_mass_kg()
    with pytest.raises(UnresolvedParameterError):
        br.compute_jaw_force()

    res = br.compute_jaw_force(actuator_force_n=80.0, linkage_ratio=2.0, efficiency=0.85)
    assert res.evidence_status == "PROVISIONAL"
    assert "BR_JAW_LINKAGE_RATIO" in res.unresolved_inputs
    assert abs(res.value - 34.0) < 1e-12


def test_tr27_model_status_and_unresolved_guards() -> None:
    tr = TR27Model()
    status = tr.get_model_status()
    assert status["robot_id"] == "tr"
    assert "TR_PHYSICAL_MASS_KG" in status["unresolved_parameters"]

    with pytest.raises(UnresolvedParameterError):
        tr.get_physical_mass_kg()
    with pytest.raises(UnresolvedParameterError):
        tr.estimate_vacuum_holding()

    res = tr.estimate_vacuum_holding(pressure_differential_pa=40000.0, efficiency_factor=0.5)
    assert res.evidence_status == "PROVISIONAL"
    assert res.value["measured_gripping_force_n"] is None
    assert "TR_VACUUM_EFFECTIVE_AREA_M2" in res.unresolved_inputs
