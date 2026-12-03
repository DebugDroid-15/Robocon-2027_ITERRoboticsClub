"""Provenance, evidence tier, and parameter registry utilities aligned with Checkpoint 1."""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
import yaml

VALID_EVIDENCE = {
    "CAD_DERIVED",
    "SOURCE_DOCUMENT",
    "MEASURED",
    "VENDOR_SPECIFICATION",
    "ANALYTICAL",
    "SIMULATED",
    "PROVISIONAL",
    "UNRESOLVED",
}

# Aligned with mustika_interfaces/msg/RobotStatus.msg
EVIDENCE_TIER_MAP: dict[str, int] = {
    "SCRIPTED": 0,
    "ANALYTICAL": 1,
    "PROVISIONAL": 2,
    "CAD_DERIVED": 2,
    "SOURCE_DOCUMENT": 2,
    "SIMULATED": 2,
    "VENDOR_SPECIFICATION": 3,
    "MEASURED": 5,
    "UNRESOLVED": 2,
}


class UnresolvedParameterError(RuntimeError):
    """Raised when a robot-specific calculation requires an unresolved parameter."""


@dataclass(frozen=True)
class CalculationResult:
    """Structured engineering calculation output with provenance metadata."""

    robot_id: str
    calculation_method: str
    value: Any
    unit: str
    evidence_status: str
    evidence_tier: int
    validity_status: str
    input_parameters: dict[str, Any]
    source_references: list[str]
    assumptions: list[str] = field(default_factory=list)
    unresolved_inputs: list[str] = field(default_factory=list)


def load_parameter_registry(path: Path) -> list[dict[str, Any]]:
    """Load and validate basic invariants of parameter_registry.yaml."""
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    params = data.get("parameters", [])
    seen_ids: set[str] = set()
    for entry in params:
        pid = entry["parameter_id"]
        if pid in seen_ids:
            raise ValueError(f"Duplicate parameter_id: {pid}")
        seen_ids.add(pid)
        if not entry.get("source"):
            raise ValueError(f"Missing source reference for {pid}")
        if entry["confidence"] not in VALID_EVIDENCE:
            raise ValueError(f"Invalid evidence classification for {pid}: {entry['confidence']}")
        if entry["confidence"] == "UNRESOLVED" and entry["value"] is not None:
            raise ValueError(f"UNRESOLVED parameter {pid} must have null value, got {entry['value']}")
    return params


def index_parameters(params: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Index parameter entries by parameter_id."""
    return {p["parameter_id"]: p for p in params}
