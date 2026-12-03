"""Central game-state manager separating robot-reported states from verified observations."""

import math
from .object_registry import ObjectLifecycleState, TrackedObject, load_cp5_object_types, load_cp5_zones


class GameStateManager:
    """Tracks registered game objects, valid zones, and detects contradictory observations."""

    def __init__(self) -> None:
        self.valid_object_types = load_cp5_object_types()
        self.zones = load_cp5_zones()
        self.objects: dict[str, TrackedObject] = {}
        self.conflicts: list[str] = []

    def register_object(
        self,
        object_id: str,
        object_type: str,
        initial_xyz_m: tuple[float, float, float] = (0.0, 0.0, 0.0),
    ) -> TrackedObject:
        if object_type not in self.valid_object_types:
            raise ValueError(f"Unknown CP5 object_type '{object_type}'")
        obj = TrackedObject(object_id=object_id, object_type=object_type, last_position_xyz_m=initial_xyz_m)
        self.objects[object_id] = obj
        return obj

    def record_robot_report(self, object_id: str, reported_state: str, stamp_s: float) -> None:
        obj = self.objects[object_id]
        obj.robot_reported_state = reported_state
        obj.history.append((stamp_s, "ROBOT_REPORT", reported_state))

    def record_independent_observation(
        self,
        object_id: str,
        new_state: ObjectLifecycleState,
        stamp_s: float,
        position_xyz_m: tuple[float, float, float] | None = None,
        zone_id: str | None = None,
        robot_id: str | None = None,
    ) -> bool:
        obj = self.objects[object_id]
        # Detect simultaneous multi-location conflict within <= 0.1s
        if (
            position_xyz_m is not None
            and obj.last_position_xyz_m is not None
            and abs(stamp_s - obj.last_observed_s) <= 0.1
        ):
            jump = math.dist(position_xyz_m, obj.last_position_xyz_m)
            if jump > 1.0:
                obj.lifecycle_state = ObjectLifecycleState.CONFLICTING
                self.conflicts.append(f"{object_id}: simultaneous location conflict ({jump:.2f}m)")
                return False

        obj.lifecycle_state = new_state
        obj.last_observed_s = stamp_s
        if position_xyz_m is not None:
            obj.last_position_xyz_m = position_xyz_m
        if zone_id is not None:
            obj.verified_zone = zone_id
        if robot_id is not None:
            obj.assigned_robot = robot_id
        obj.history.append((stamp_s, "VERIFIED_OBS", new_state.value))
        return True
