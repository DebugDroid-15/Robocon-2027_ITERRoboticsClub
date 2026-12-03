"""Checkpoint 10 provenance and security-boundary descriptors."""

from dataclasses import dataclass


@dataclass(frozen=True)
class RefereeProvenance:
    official_rulebook_available: bool = False
    official_field_appendix_available: bool = False
    team_br_available: bool = False
    team_rationale_available: bool = False
    official_scoring_enabled: bool = False
    independent_from_autonomy: bool = True
    can_clear_cp7_estop: bool = False
    can_arm_robot: bool = False
