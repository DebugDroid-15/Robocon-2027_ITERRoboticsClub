"""Rule provenance classifications and governance invariants."""

from dataclasses import dataclass
from enum import Enum


class RuleProvenanceClassification(str, Enum):
    OFFICIAL_VERIFIED = "OFFICIAL_VERIFIED"
    SOURCE_DERIVED = "SOURCE_DERIVED"
    PROVISIONAL = "PROVISIONAL"
    UNRESOLVED = "UNRESOLVED"
    DISABLED = "DISABLED"


class ProvenanceViolationError(ValueError):
    """Raised when a provisional/unresolved rule attempts to masquerade as official."""


@dataclass(frozen=True)
class RuleProvenance:
    classification: RuleProvenanceClassification
    source: str | None = None

    def validate(self, ruleset_scope: str = "provisional") -> None:
        if self.classification == RuleProvenanceClassification.OFFICIAL_VERIFIED and not self.source:
            raise ProvenanceViolationError("OFFICIAL_VERIFIED rule requires an authoritative source reference")
        if ruleset_scope == "official" and self.classification in {
            RuleProvenanceClassification.PROVISIONAL,
            RuleProvenanceClassification.UNRESOLVED,
        }:
            raise ProvenanceViolationError(
                f"Cannot register {self.classification.value} rule into official ruleset"
            )
