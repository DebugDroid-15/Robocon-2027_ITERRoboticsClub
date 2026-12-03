"""Sensor configuration & provenance validator (Checkpoint 8)."""

from pathlib import Path
from typing import Any
import yaml

SENSOR_TIERS = {
    "TIER_0_VISUAL",
    "TIER_1_SYNTHETIC_SENSOR",
    "TIER_2_PHYSICS_SIMULATED",
    "TIER_3_CALIBRATED",
    "TIER_4_VALIDATED",
}


def validate_sensor_config(config_path: Path) -> dict[str, Any]:
    data = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Expected mapping in {config_path}")
    for s in data.get("sensors", []):
        if not s.get("mounting_frame") or not s.get("parent_frame"):
            raise ValueError(f"Missing mounting/parent frame in {s.get('sensor_id')}")
        if float(s.get("update_hz", 0.0)) <= 0.0:
            raise ValueError(f"Invalid update_hz in {s.get('sensor_id')}")
        if s.get("fidelity_tier") not in SENSOR_TIERS:
            raise ValueError(f"Invalid fidelity_tier in {s.get('sensor_id')}")
        if not s.get("source"):
            raise ValueError(f"Missing source provenance in {s.get('sensor_id')}")
    return data
