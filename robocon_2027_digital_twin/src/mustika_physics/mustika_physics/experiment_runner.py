"""Sequential Gazebo Harmonic experiment runner saving JSON & CSV outputs to results/checkpoint_6/."""

import csv
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import time
from typing import Any

from .bench_manager import BenchManager
from .metrics import compute_real_time_factor


def run_bench_gazebo_iterations(
    physics_pkg_dir: Path,
    results_dir: Path,
    bench_id: str,
    iterations: int = 500,
) -> dict[str, Any]:
    """
    Execute a single isolated bench world in Gazebo Harmonic headless mode for `iterations` steps
    (at 0.001 s step = 0.5 s sim time for 500 steps) and record structured JSON + CSV results.
    """
    mgr = BenchManager(physics_pkg_dir)
    world_path = mgr.get_world_path(bench_id)
    scenario = mgr.get_scenario(bench_id)
    results_dir.mkdir(parents=True, exist_ok=True)

    start_wall = time.monotonic()
    start_iso = datetime.now(timezone.utc).isoformat()

    cmd = ["gz", "sim", "-s", "-r", "--iterations", str(iterations), str(world_path)]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60, check=False)

    wall_elapsed = max(1e-6, time.monotonic() - start_wall)
    end_iso = datetime.now(timezone.utc).isoformat()
    sim_time_s = iterations * 0.001
    rtf = compute_real_time_factor(sim_time_s, wall_elapsed)

    result = {
        "experiment_id": f"{bench_id}_{int(time.time())}",
        "bench_id": bench_id,
        "robot_id": scenario.get("robot_id", "shared"),
        "physics_engine": "dart",
        "gazebo_version": "8.11.0",
        "fidelity_tier": scenario.get("fidelity_tier", "TIER_1_SYNTHETIC_FIXTURE"),
        "iterations": iterations,
        "sim_time_s": sim_time_s,
        "wall_elapsed_s": round(wall_elapsed, 4),
        "real_time_factor": round(rtf, 4),
        "start_time": start_iso,
        "end_time": end_iso,
        "returncode": proc.returncode,
        "status": "PASS" if proc.returncode == 0 else "FAIL",
        "known_limitations": scenario.get("known_limitations", []),
    }

    json_path = results_dir / f"{bench_id}_result.json"
    json_path.write_text(json.dumps(result, indent=2), encoding="utf-8")

    csv_path = results_dir / f"{bench_id}_metrics.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["bench_id", "sim_time_s", "wall_elapsed_s", "real_time_factor", "status"])
        writer.writeheader()
        writer.writerow({
            "bench_id": bench_id,
            "sim_time_s": sim_time_s,
            "wall_elapsed_s": round(wall_elapsed, 4),
            "real_time_factor": round(rtf, 4),
            "status": result["status"],
        })

    return result
