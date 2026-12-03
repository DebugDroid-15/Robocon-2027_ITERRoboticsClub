"""Static & provenance validation helpers for mustika_physics."""

from pathlib import Path
import xml.etree.ElementTree as ET
from .provenance import validate_physics_provenance


def validate_all_configs(physics_pkg_dir: Path) -> list[str]:
    validated = []
    for yml in sorted((physics_pkg_dir / "config").glob("*.yaml")):
        validate_physics_provenance(yml)
        validated.append(yml.name)
    return validated


def validate_all_worlds(physics_pkg_dir: Path) -> list[str]:
    validated = []
    for sdf in sorted((physics_pkg_dir / "worlds").glob("*.sdf")):
        root = ET.fromstring(sdf.read_text(encoding="utf-8"))
        if root.tag != "sdf" or root.find("world") is None:
            raise ValueError(f"Invalid SDF world: {sdf}")
        validated.append(sdf.name)
    return validated
