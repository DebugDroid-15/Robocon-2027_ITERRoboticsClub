import json
from pathlib import Path
import xml.etree.ElementTree as ET
import jsonschema
from jsonschema import Draft202012Validator, RefResolver
import pytest
import yaml

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src" / "mustika_arena"))
from mustika_arena.spawner import ObjectSpawnManager, SpawnError


def test_arena_configs_and_zone_uniqueness() -> None:
    ws_root = Path(__file__).resolve().parents[2]
    arena_dir = ws_root / "src" / "mustika_arena"
    geom = yaml.safe_load((arena_dir / "config" / "arena_geometry.yaml").read_text(encoding="utf-8"))
    zones = yaml.safe_load((arena_dir / "config" / "arena_zones.yaml").read_text(encoding="utf-8"))["zones"]
    objs = yaml.safe_load((arena_dir / "config" / "game_object_registry.yaml").read_text(encoding="utf-8"))["objects"]

    assert geom["board"]["length_m"] == 11.0
    assert geom["board"]["width_m"] == 11.0
    assert geom["platforms"]["l1"]["elevation_m"] == 0.600
    assert geom["platforms"]["l2"]["elevation_m"] == 0.900

    zone_ids = [z["zone_id"] for z in zones]
    assert len(zone_ids) == len(set(zone_ids)), f"Duplicate zone_id: {zone_ids}"

    assert set(objs.keys()) == {"earth_block", "sky_block", "mustika_ball"}


def test_sdf_files_and_model_directories_valid() -> None:
    ws_root = Path(__file__).resolve().parents[2]
    arena_dir = ws_root / "src" / "mustika_arena"

    model_dirs = [
        arena_dir / "models" / "arena",
        arena_dir / "models" / "game_objects" / "earth_block",
        arena_dir / "models" / "game_objects" / "sky_block",
        arena_dir / "models" / "game_objects" / "mustika_ball",
    ]
    for mdir in model_dirs:
        assert (mdir / "model.config").exists()
        sdf_root = ET.fromstring((mdir / "model.sdf").read_text(encoding="utf-8"))
        assert sdf_root.tag == "sdf"
        assert sdf_root.find(".//collision") is not None
        assert sdf_root.find(".//visual") is not None

    for world_name in ["robocon_2027_provisional.sdf", "test_arena.sdf"]:
        wroot = ET.fromstring((arena_dir / "worlds" / world_name).read_text(encoding="utf-8"))
        assert wroot.tag == "sdf"
        assert wroot.find("world") is not None


def test_object_spawn_remove_reset_and_rejections() -> None:
    ws_root = Path(__file__).resolve().parents[2]
    arena_dir = ws_root / "src" / "mustika_arena"
    mgr = ObjectSpawnManager(arena_dir, executor=None)

    # Valid spawn & multiple objects
    e1 = mgr.spawn("earth_01", "earth_block", (-3.6, 3.8, 0.175, 0.0, 0.0, 0.0))
    s1 = mgr.spawn("sky_01", "sky_block", (-3.6, 3.2, 0.100, 0.0, 0.0, 0.0))
    assert e1.entity_name == "earth_01" and s1.model_name == "sky_block"

    # Duplicate entity name rejected
    with pytest.raises(SpawnError):
        mgr.spawn("earth_01", "earth_block", (0.0, 0.0, 0.5, 0.0, 0.0, 0.0))

    # Unknown model rejected
    with pytest.raises(SpawnError):
        mgr.spawn("bad_01", "nonexistent_block", (0.0, 0.0, 0.5, 0.0, 0.0, 0.0))

    # Out-of-bounds pose rejected
    with pytest.raises(SpawnError):
        mgr.spawn("oob_01", "earth_block", (10.0, 0.0, 0.5, 0.0, 0.0, 0.0))

    # Reset & remove
    reset_e1 = mgr.reset("earth_01")
    assert reset_e1.current_pose == e1.initial_pose
    mgr.remove("earth_01")
    assert "earth_01" not in mgr.entities


def test_checkpoint_5_scenarios_conform_to_schema() -> None:
    ws_root = Path(__file__).resolve().parents[2]
    schemas_dir = ws_root / "schemas"
    common = json.loads((schemas_dir / "common.schema.json").read_text(encoding="utf-8"))
    scen_schema = json.loads((schemas_dir / "scenario.schema.json").read_text(encoding="utf-8"))
    store = {common["$id"]: common, scen_schema["$id"]: scen_schema}
    validator = Draft202012Validator(
        scen_schema,
        resolver=RefResolver(base_uri=scen_schema["$id"], referrer=scen_schema, store=store),
        format_checker=jsonschema.FormatChecker(),
    )

    scen_dir = ws_root / "data" / "scenarios"
    scen_files = list(scen_dir.glob("*.json"))
    assert len(scen_files) >= 5
    for sf in scen_files:
        validator.validate(json.loads(sf.read_text(encoding="utf-8")))
