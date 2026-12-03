"""Named coordinate frame transforms and Fusion-to-REP-103 conversion."""

from dataclasses import dataclass
import numpy as np
from numpy.typing import NDArray
from .transformations import validate_transform, invert_transform, compose_transforms


# Exact proper rotation from Fusion (X right, Y back, Z up; front = -Y)
# to ROS REP-103 (X forward, Y left, Z up): (x_r, y_r, z_r) = (-y_c, x_c, z_c).
FUSION_TO_REP103_ROTATION: NDArray[np.float64] = np.array([
    [0.0, -1.0, 0.0],
    [1.0, 0.0, 0.0],
    [0.0, 0.0, 1.0],
], dtype=np.float64)


@dataclass(frozen=True)
class FrameTransform:
    """Directed transform T_parent_child mapping points in child_frame to parent_frame."""

    parent_frame: str
    child_frame: str
    matrix: NDArray[np.float64]

    def __post_init__(self) -> None:
        validate_transform(self.matrix)

    def inverse(self) -> "FrameTransform":
        return FrameTransform(
            parent_frame=self.child_frame,
            child_frame=self.parent_frame,
            matrix=invert_transform(self.matrix),
        )


class FrameRegistry:
    """Simple directed tree/registry of named coordinate transforms."""

    def __init__(self) -> None:
        self._edges: dict[tuple[str, str], NDArray[np.float64]] = {}

    def register(self, parent_frame: str, child_frame: str, matrix: NDArray[np.float64]) -> None:
        mat = validate_transform(matrix)
        self._edges[(parent_frame, child_frame)] = mat
        self._edges[(child_frame, parent_frame)] = invert_transform(mat)

    def get_transform(self, target_frame: str, source_frame: str) -> NDArray[np.float64]:
        """Find transform T_target_source via BFS over registered edges."""
        if target_frame == source_frame:
            return np.eye(4, dtype=np.float64)
        visited = {target_frame}
        queue: list[tuple[str, NDArray[np.float64]]] = [(target_frame, np.eye(4, dtype=np.float64))]
        while queue:
            curr, t_target_curr = queue.pop(0)
            for (p, c), t_pc in self._edges.items():
                if p == curr and c not in visited:
                    t_next = compose_transforms(t_target_curr, t_pc)
                    if c == source_frame:
                        return t_next
                    visited.add(c)
                    queue.append((c, t_next))
        raise KeyError(f"No transform path from '{source_frame}' to '{target_frame}'")
