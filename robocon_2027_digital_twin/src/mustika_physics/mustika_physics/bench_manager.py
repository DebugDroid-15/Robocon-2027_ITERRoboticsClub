"""Bench registry and configuration loader for all 8 isolated physics benches."""

from pathlib import Path
import json
from typing import Any


BENCHES: dict[str, dict[str, str]] = {
    "bench_1_br_omni": {"world": "br_omni_contact_bench.sdf", "scenario": "br_omni_contact.json"},
    "bench_2_tr_mecanum": {"world": "tr_mecanum_contact_bench.sdf", "scenario": "tr_mecanum_contact.json"},
    "bench_3_ramp_traction": {"world": "ramp_traction_bench.sdf", "scenario": "ramp_traction.json"},
    "bench_4_elevator": {"world": "elevator_bench.sdf", "scenario": "elevator_motion.json"},
    "bench_5_jaw_contact": {"world": "jaw_contact_bench.sdf", "scenario": "jaw_gripping.json"},
    "bench_6_vacuum_gripper": {"world": "vacuum_gripper_bench.sdf", "scenario": "vacuum_retention.json"},
    "bench_7_climbing_stability": {"world": "climbing_stability_bench.sdf", "scenario": "climbing_stability.json"},
    "bench_8_collision": {"world": "collision_bench.sdf", "scenario": "collision_response.json"},
}


class BenchManager:
    """Manages isolated bench worlds and scenarios."""

    def __init__(self, physics_pkg_dir: Path) -> None:
        self.pkg_dir = physics_pkg_dir

    def list_benches(self) -> list[str]:
        return sorted(BENCHES.keys())

    def get_world_path(self, bench_id: str) -> Path:
        if bench_id not in BENCHES:
            raise KeyError(f"Unknown bench_id: {bench_id}")
        return self.pkg_dir / "worlds" / BENCHES[bench_id]["world"]

    def get_scenario(self, bench_id: str) -> dict[str, Any]:
        if bench_id not in BENCHES:
            raise KeyError(f"Unknown bench_id: {bench_id}")
        p = self.pkg_dir / "scenarios" / BENCHES[bench_id]["scenario"]
        return json.loads(p.read_text(encoding="utf-8"))
