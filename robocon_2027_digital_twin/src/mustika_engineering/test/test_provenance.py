from pathlib import Path
from mustika_engineering.provenance import load_parameter_registry


def test_parameter_registry_invariants() -> None:
    repo_root = Path(__file__).resolve().parents[3]
    registry_path = repo_root / "data" / "parameters" / "parameter_registry.yaml"
    params = load_parameter_registry(registry_path)
    assert len(params) >= 10
    unresolved = [p for p in params if p["confidence"] == "UNRESOLVED"]
    assert len(unresolved) >= 3
    for p in unresolved:
        assert p["value"] is None
