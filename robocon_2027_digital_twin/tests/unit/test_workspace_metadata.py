from pathlib import Path
import xml.etree.ElementTree as ET


def test_ros_package_metadata_and_uniqueness() -> None:
    ws_root = Path(__file__).resolve().parents[2]
    src_dir = ws_root / "src"
    pkg_xmls = list(src_dir.glob("*/package.xml"))
    assert len(pkg_xmls) == 13
    names = []
    for p in pkg_xmls:
        root = ET.fromstring(p.read_text(encoding="utf-8"))
        name_el = root.find("name")
        assert name_el is not None and name_el.text
        names.append(name_el.text.strip())

    assert len(names) == len(set(names)), f"Duplicate package names found: {names}"
    assert set(names) == {
        "mustika_interfaces",
        "mustika_engineering",
        "mustika_bringup",
        "mustika_scenarios",
        "mustika_tr_description",
        "mustika_br_description",
        "mustika_arena",
        "mustika_physics",
        "mustika_control",
        "mustika_sensors",
        "mustika_autonomy",
        "mustika_referee",
        "mustika_training",
    }
