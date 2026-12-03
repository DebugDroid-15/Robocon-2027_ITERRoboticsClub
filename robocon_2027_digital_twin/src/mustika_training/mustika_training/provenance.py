"""Checkpoint 11 training provenance descriptors."""

from dataclasses import dataclass


@dataclass(frozen=True)
class TrainingProvenance:
    classification: str = "ENGINEERING_TRAINING"
    cannot_bypass_cp7_safety: bool = True
    simulation_only_achievements: bool = True
    gpu_acceleration_claimed: bool = False
