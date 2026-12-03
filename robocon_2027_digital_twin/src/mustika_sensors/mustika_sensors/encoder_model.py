"""Configurable simulated wheel encoder model (quantization, noise, dropout)."""

import math
import numpy as np


class SimulatedEncoderModel:
    """Separates simulated quantized/noisy encoder feedback from Gazebo ground truth."""

    def __init__(
        self,
        expected_joints: list[str],
        counts_per_rev: int = 4096,
        noise_stddev_rad: float = 0.0005,
        seed: int = 42,
    ) -> None:
        if counts_per_rev <= 0:
            raise ValueError("counts_per_rev must be > 0")
        self.expected_joints = expected_joints
        self.counts_per_rev = counts_per_rev
        self.step_rad = (2.0 * math.pi) / counts_per_rev
        self.noise_stddev_rad = noise_stddev_rad
        self._rng = np.random.default_rng(seed)

    def encode(
        self,
        joint_positions_rad: dict[str, float],
        joint_velocities_rad_s: dict[str, float],
        dropout_joints: set[str] | None = None,
    ) -> tuple[dict[str, float], dict[str, float], list[str]]:
        """Quantize & add deterministic noise. Returns (pos, vel, missing_joints)."""
        dropout = dropout_joints or set()
        missing = [j for j in self.expected_joints if j not in joint_positions_rad or j in dropout]
        pos_out: dict[str, float] = {}
        vel_out: dict[str, float] = {}
        for j in self.expected_joints:
            if j in missing:
                continue
            noisy_p = joint_positions_rad[j] + float(self._rng.normal(0.0, self.noise_stddev_rad))
            quant_p = round(noisy_p / self.step_rad) * self.step_rad
            pos_out[j] = quant_p
            vel_out[j] = joint_velocities_rad_s.get(j, 0.0) + float(self._rng.normal(0.0, self.noise_stddev_rad * 2.0))
        return pos_out, vel_out, missing
