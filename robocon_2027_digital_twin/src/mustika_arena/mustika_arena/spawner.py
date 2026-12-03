"""Reusable Gazebo Harmonic object spawner, remover, and reset manager (separate from referee)."""

from dataclasses import dataclass
import math
from pathlib import Path
import subprocess
from typing import Callable
import yaml


class SpawnError(ValueError):
    """Raised on invalid model, duplicate entity ID, or invalid spawn pose."""


@dataclass
class SpawnedEntity:
    entity_name: str
    model_name: str
    initial_pose: tuple[float, float, float, float, float, float]
    current_pose: tuple[float, float, float, float, float, float]


def _validate_pose(pose: tuple[float, float, float, float, float, float], board_half_m: float = 5.5) -> None:
    if len(pose) != 6 or not all(math.isfinite(float(v)) for v in pose):
        raise SpawnError(f"Pose must be 6 finite floats (x,y,z,r,p,y), got {pose}")
    x, y, z = pose[0], pose[1], pose[2]
    if abs(x) > board_half_m or abs(y) > board_half_m or z < 0.0 or z > 5.0:
        raise SpawnError(f"Pose ({x}, {y}, {z}) outside arena bounds (+/-{board_half_m}m XY, [0,5]m Z)")


class ObjectSpawnManager:
    """Tracks and executes spawn, remove, and reset operations for reusable game objects."""

    def __init__(
        self,
        arena_pkg_dir: Path,
        world_name: str = "robocon_2027_provisional",
        executor: Callable[[list[str]], int] | None = None,
    ) -> None:
        self.arena_pkg_dir = arena_pkg_dir
        self.world_name = world_name
        reg_path = arena_pkg_dir / "config" / "game_object_registry.yaml"
        self.registry: dict[str, dict] = yaml.safe_load(reg_path.read_text(encoding="utf-8"))["objects"]
        self.entities: dict[str, SpawnedEntity] = {}
        self._executor = executor

    def _model_sdf_path(self, model_name: str) -> Path:
        if model_name not in self.registry:
            raise SpawnError(f"Unknown game object model: '{model_name}'")
        sdf_path = self.arena_pkg_dir / "models" / "game_objects" / model_name / "model.sdf"
        if not sdf_path.exists():
            raise SpawnError(f"Model SDF missing: {sdf_path}")
        return sdf_path

    def spawn(
        self,
        entity_name: str,
        model_name: str,
        pose_xyz_rpy: tuple[float, float, float, float, float, float],
    ) -> SpawnedEntity:
        if not entity_name or not entity_name.replace("_", "").isalnum():
            raise SpawnError(f"Invalid entity_name: '{entity_name}'")
        if entity_name in self.entities:
            raise SpawnError(f"Duplicate entity_name: '{entity_name}'")
        _validate_pose(pose_xyz_rpy)
        sdf_path = self._model_sdf_path(model_name)

        if self._executor is not None:
            x, y, z, r, p, yaw = pose_xyz_rpy
            cmd = [
                "ros2", "run", "ros_gz_sim", "create",
                "-world", self.world_name,
                "-file", str(sdf_path),
                "-name", entity_name,
                "-x", str(x), "-y", str(y), "-z", str(z),
                "-R", str(r), "-P", str(p), "-Y", str(yaw),
            ]
            rc = self._executor(cmd)
            if rc != 0:
                raise RuntimeError(f"Gazebo spawn failed (rc={rc}) for {entity_name}")

        ent = SpawnedEntity(entity_name, model_name, pose_xyz_rpy, pose_xyz_rpy)
        self.entities[entity_name] = ent
        return ent

    def remove(self, entity_name: str) -> None:
        if entity_name not in self.entities:
            raise SpawnError(f"Cannot remove unknown entity: '{entity_name}'")
        if self._executor is not None:
            cmd = [
                "gz", "service", "-s", f"/world/{self.world_name}/remove",
                "--reqtype", "gz.msgs.Entity", "--reptype", "gz.msgs.Boolean",
                "--timeout", "2000", "--req", f'name: "{entity_name}" type: MODEL',
            ]
            self._executor(cmd)
        del self.entities[entity_name]

    def reset(self, entity_name: str) -> SpawnedEntity:
        if entity_name not in self.entities:
            raise SpawnError(f"Cannot reset unknown entity: '{entity_name}'")
        ent = self.entities[entity_name]
        model_name = ent.model_name
        init_pose = ent.initial_pose
        self.remove(entity_name)
        return self.spawn(entity_name, model_name, init_pose)


def default_subprocess_executor(cmd: list[str]) -> int:
    return subprocess.run(cmd, check=False).returncode
