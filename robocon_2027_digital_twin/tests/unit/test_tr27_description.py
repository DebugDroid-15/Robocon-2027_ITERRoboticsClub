from pathlib import Path
import xml.etree.ElementTree as ET
import yaml
import numpy as np

from mustika_engineering.kinematics import MecanumDriveKinematics


def _expand_tr27_urdf() -> ET.Element:
    """Expand tr27.urdf.xacro using pkg_dir arg so it works both pre- and post-colcon build."""
    import subprocess
    ws_root = Path(__file__).resolve().parents[2]
    pkg_dir = ws_root / "src" / "mustika_tr_description"
    xml_out = subprocess.check_output(
        ["xacro", str(pkg_dir / "urdf" / "tr27.urdf.xacro"), f"pkg_dir:={pkg_dir}"],
        text=True,
    )
    return ET.fromstring(xml_out)


def test_tr27_urdf_links_joints_and_tf_tree() -> None:
    root = _expand_tr27_urdf()
    assert root.tag == "robot"
    assert root.attrib["name"] == "mustika_tr27"

    links = [el.attrib["name"] for el in root.findall("link")]
    joints = root.findall("joint")
    joint_names = [j.attrib["name"] for j in joints]

    # Uniqueness
    assert len(links) == len(set(links)), f"Duplicate links: {links}"
    assert len(joint_names) == len(set(joint_names)), f"Duplicate joints: {joint_names}"

    # No fabricated inertials in visual-only Checkpoint 3
    for link_el in root.findall("link"):
        assert link_el.find("inertial") is None, f"Unexpected inertial on {link_el.attrib['name']}"

    # 5 separate vacuum cups + independent ball quill
    for cup in ["tr_vacuum_cup_1_link", "tr_vacuum_cup_2_link", "tr_vacuum_cup_3_link", "tr_vacuum_cup_4_link", "tr_bellows_cup_link"]:
        assert cup in links
    assert "tr_ball_quill_link" in links

    # Valid parent/child connectivity and single root (tr_base_link)
    children = set()
    parent_map = {}
    for j in joints:
        p = j.find("parent").attrib["link"]
        c = j.find("child").attrib["link"]
        assert p in links and c in links
        assert p != c
        assert c not in children, f"Multiple parents for {c}"
        children.add(c)
        parent_map[c] = p

    roots = set(links) - children
    assert roots == {"tr_base_link"}, f"Expected single root tr_base_link, got {roots}"


def test_tr27_configs_and_mecanum_kinematics_integration() -> None:
    ws_root = Path(__file__).resolve().parents[2]
    geom = yaml.safe_load((ws_root / "src" / "mustika_tr_description" / "config" / "tr27_geometry.yaml").read_text(encoding="utf-8"))
    prov = yaml.safe_load((ws_root / "src" / "mustika_tr_description" / "config" / "tr27_provenance.yaml").read_text(encoding="utf-8"))

    assert geom["wheel_geometry"]["diameter_m"] == 0.152
    assert prov["inertial_status"] == "UNRESOLVED"

    # Integrate with Checkpoint 2 MecanumDriveKinematics using parameterized dimensions
    mec = MecanumDriveKinematics.from_dimensions(
        wheelbase_m=geom["wheel_geometry"]["wheelbase_m"],
        track_width_m=geom["wheel_geometry"]["track_width_m"],
        wheel_radius_m=geom["wheel_geometry"]["radius_m"],
    )
    twist = (0.5, -0.3, 0.8)
    assert np.allclose(mec.forward_kinematics(mec.inverse_kinematics(*twist)), twist, atol=1e-9)
