"""Physics provenance and fidelity tier validation (Checkpoint 6)."""

from typing import Any
import yaml
from pathlib import Path

FIDELITY_TIERS = {
    "TIER_0_VISUAL",
    "TIER_1_SYNTHETIC_FIXTURE",
    "TIER_2_PHYSICS_PROVISIONAL",
    "TIER_3_CALIBRATED_CANDIDATE",
    "TIER_4_VALIDATED",
}


def validate_physics_provenance(config_path: Path) -> dict[str, Any]:
    """Validate that a physics YAML config declares fidelity_tier and source."""
    data = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Expected mapping in {config_path}")

    # Check top-level or nested entries
    entries = []
    for k in ("profiles", "contact_sets"):
        if k in data and isinstance(data[k], dict):
            entries.extend(data[k].values())
    if not entries:
        entries = [data]

    for entry in entries:
        tier = entry.get("fidelity_tier")
        if tier not in FIDELITY_TIERS:
            raise ValueError(f"Missing or invalid fidelity_tier in {config_path}: {tier}")
        if not entry.get("source"):
            raise ValueError(f"Missing source provenance in {config_path}")
    return data
