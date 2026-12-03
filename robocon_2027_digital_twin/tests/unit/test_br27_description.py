from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET
import numpy as np
import yaml

from mustika_engineering.kinematics import OmniDriveKinematics


def _expand_br27_urdf(wheel_axis_mode: str = "shaft_bore_candidate") -> ET.Element:
    ws_root = Path(__file__).resolve().parents[2]
    pkg_dir = ws_root / "src" / "mustika_br_description"
    xml_out = subprocess.check_output(
        [
            "xacro",
            str(pkg_dir / "urdf" / "br27.urdf.xacro"),
            f"pkg_dir:={pkg_dir}",
            f"wheel_axis_mode:={wheel_axis_mode}",
        ],
        text=True,
    )
    return ET.fromstring(xml_out)


def test_br27_urdf_links_joints_and_tf_tree() -> None:
    root = _expand_br27_urdf("shaft_bore_candidate")
    assert root.tag == "robot"
    assert root.attrib["name"] == "mustika_br27"

    links = [el.attrib["name"] for el in root.findall("link")]
    joints = root.findall("joint")
    joint_names = [j.attrib["name"] for j in joints]

    assert len(links) == len(set(links))
    assert len(joint_names) == len(set(joint_names))

    # Zero fabricated inertials in visual-only Checkpoint 4
    for link_el in root.findall("link"):
        assert link_el.find("inertial") is None, f"Unexpected inertial on {link_el.attrib['name']}"

    # Independent jaws, front climb + rollers, two-stage serial rear support
    for req_link in [
        "br_left_jaw_link", "br_right_jaw_link",
        "br_front_left_carriage_link", "br_front_right_carriage_link",
        "br_front_left_roller_link", "br_front_right_roller_link",
        "br_rear_mid_support_link", "br_rear_lower_support_link",
    ]:
        assert req_link in links

    children = set()
    for j in joints:
        p = j.find("parent").attrib["link"]
        c = j.find("child").attrib["link"]
        assert p in links and c in links and p != c
        assert c not in children
        children.add(c)

    assert set(links) - children == {"br_base_link"}


def test_br27_wheel_axis_mode_configurability_and_omni_kinematics() -> None:
    root_cad = _expand_br27_urdf("cad_reported_z")
    fl_joint_cad = [j for j in root_cad.findall("joint") if j.attrib["name"] == "br_front_left_wheel_joint"][0]
    assert fl_joint_cad.find("axis").attrib["xyz"] == "0 0 1"

    root_bore = _expand_br27_urdf("shaft_bore_candidate")
    fl_joint_bore = [j for j in root_bore.findall("joint") if j.attrib["name"] == "br_front_left_wheel_joint"][0]
    assert fl_joint_bore.find("axis").attrib["xyz"] != "0 0 1"

    ws_root = Path(__file__).resolve().parents[2]
    geom = yaml.safe_load((ws_root / "src" / "mustika_br_description" / "config" / "br27_geometry.yaml").read_text(encoding="utf-8"))
    prov = yaml.safe_load((ws_root / "src" / "mustika_br_description" / "config" / "br27_provenance.yaml").read_text(encoding="utf-8"))
    assert geom["wheel_geometry"]["diameter_m"] == 0.0762
    assert prov["inertial_status"] == "UNRESOLVED"

    # Synthetic omni-drive kinematics integration (not verified physical BR-27)
    omni = OmniDriveKinematics.synthetic_symmetric_diagonal(
        layout_radius_m=geom["wheel_geometry"]["layout_radius_m"],
        wheel_radius_m=geom["wheel_geometry"]["radius_m"],
    )
    twist = (0.4, -0.2, 0.7)
    assert np.allclose(omni.forward_kinematics(omni.inverse_kinematics(*twist)), twist, atol=1e-9)
