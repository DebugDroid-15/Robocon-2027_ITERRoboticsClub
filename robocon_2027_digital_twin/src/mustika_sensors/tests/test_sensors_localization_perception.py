from pathlib import Path
import math
import sys
import xml.etree.ElementTree as ET
import numpy as np
import pytest

PKG_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PKG_DIR))

from mustika_sensors.encoder_model import SimulatedEncoderModel
from mustika_sensors.metrics import localization_errors, precision_recall
from mustika_sensors.object_tracker import ObjectTracker
from mustika_sensors.perception import ClassicalObjectDetector
from mustika_sensors.provenance import validate_sensor_config
from mustika_sensors.sensor_fusion import SensorFusionPipeline
from mustika_sensors.sensor_health import SensorHealthMonitor, SensorHealthState


def test_sensor_configs_and_tf_frames_valid() -> None:
    br_cfg = validate_sensor_config(PKG_DIR / "config" / "br27_sensors.yaml")
    tr_cfg = validate_sensor_config(PKG_DIR / "config" / "tr27_sensors.yaml")
    assert len(br_cfg["sensors"]) == 4
    assert len(tr_cfg["sensors"]) == 4

    # Verify TF2 sensor frames exist in expanded BR & TR URDFs
    import subprocess
    ws_root = PKG_DIR.parents[1]
    for pkg_name, prefix in [("mustika_br_description", "br_"), ("mustika_tr_description", "tr_")]:
        pdir = ws_root / "src" / pkg_name
        xacro_name = "br27.urdf.xacro" if "br" in pkg_name else "tr27.urdf.xacro"
        xml_out = subprocess.check_output(["xacro", str(pdir / "urdf" / xacro_name), f"pkg_dir:={pdir}"], text=True)
        links = {el.attrib["name"] for el in ET.fromstring(xml_out).findall("link")}
        for s in ["imu_link", "camera_link", "camera_optical_frame", "depth_camera_link", "depth_optical_frame", "lidar_link"]:
            assert f"{prefix}{s}" in links


def test_simulated_encoder_quantization_and_dropout() -> None:
    enc = SimulatedEncoderModel(["fl", "fr", "rl", "rr"], counts_per_rev=4096, noise_stddev_rad=0.0, seed=42)
    pos, vel, missing = enc.encode(
        {"fl": 1.0, "fr": 1.0, "rl": 1.0, "rr": 1.0},
        {"fl": 2.0, "fr": 2.0, "rl": 2.0, "rr": 2.0},
        dropout_joints={"rr"},
    )
    assert missing == ["rr"]
    assert abs(pos["fl"] - 1.0) <= (2.0 * math.pi / 4096.0)
    assert vel["fl"] == 2.0


def test_ekf_localization_and_sensor_fusion_accuracy() -> None:
    fusion = SensorFusionPipeline(max_staleness_s=0.25)
    gt_traj = []
    est_traj = []
    # Simulated 2.0 s straight-line run at vx = 0.5 m/s (estimator NEVER sees gt_traj)
    for k in range(21):
        t = k * 0.1
        gt_traj.append((0.5 * t, 0.0, 0.0))
        est = fusion.step(t, wheel_odom=(t, 0.5, 0.0, 0.0), imu_wz=(t, 0.0))
        est_traj.append((est.x_m, est.y_m, est.yaw_rad))

    errs = localization_errors(gt_traj, est_traj)
    assert errs["rmse_pos_m"] < 0.05
    assert errs["max_yaw_rad"] < 0.01

    # Stale measurement rejection
    fusion.step(3.0, wheel_odom=(2.0, 0.5, 0.0, 0.0), imu_wz=(2.0, 0.0))
    assert fusion.rejected_stale_count == 2


def test_classical_cv_perception_and_tracking() -> None:
    # Construct synthetic BGR image matching Earth (brown), Sky (blue), Mustika (yellow)
    bgr = np.zeros((240, 320, 3), dtype=np.uint8)
    bgr[60:110, 40:90] = (30, 75, 130)    # Earth brown in BGR
    bgr[70:120, 140:190] = (230, 160, 50)  # Sky blue in BGR
    bgr[80:130, 230:280] = (40, 210, 240)  # Mustika yellow in BGR
    depth = np.full((240, 320), 1.5, dtype=np.float32)

    det = ClassicalObjectDetector()
    objs = det.detect(bgr, depth_image_m=depth, frame_id="tr_camera_optical_frame", timestamp_s=1.0)
    classes = {o.object_class for o in objs}
    assert classes == {"earth_block", "sky_block", "mustika_ball"}
    for o in objs:
        assert o.position_cam_m is not None
        assert math.isclose(o.position_cam_m[2], 1.5, abs_tol=0.01)

    prec, rec = precision_recall(tp=3, fp=0, fn=0)
    assert prec == 1.0 and rec == 1.0

    # Temporal tracking persistence & lost detection
    tracker = ObjectTracker(max_assoc_dist_m=0.35, lost_timeout_s=1.0)
    t1 = tracker.update(objs, now_s=1.0)
    ids_1 = {t.object_class: t.track_id for t in t1}
    t2 = tracker.update(objs, now_s=1.2)
    ids_2 = {t.object_class: t.track_id for t in t2}
    assert ids_1 == ids_2  # IDs persist across frames

    t3 = tracker.update([], now_s=2.5)
    assert all(t.status == "LOST" for t in t3)


def test_sensor_health_monitor_and_fault_integration() -> None:
    from mustika_control.faults import FaultManager
    fm = FaultManager("tr")
    mon = SensorHealthMonitor("tr", {"tr_imu": 100.0, "tr_lidar": 10.0}, fault_manager=fm)
    assert mon.evaluate(0.0)["tr_imu"].status == SensorHealthState.INITIALIZING

    mon.record_sample("tr_imu", 1.0)
    mon.record_sample("tr_imu", 1.01)
    assert mon.evaluate(1.02)["tr_imu"].status == SensorHealthState.HEALTHY
    assert mon.evaluate(1.7)["tr_imu"].status == SensorHealthState.STALE
    assert mon.evaluate(3.5)["tr_imu"].status == SensorHealthState.DISCONNECTED
    assert fm.has_blocking_fault() is True
