"""Evidence classification and independent verification logic."""

from dataclasses import dataclass

from .event_collector import CompetitionEvent, EventSource, EvidenceLevel


@dataclass(frozen=True)
class VerificationResult:
    verified: bool
    level: EvidenceLevel
    status: str  # VERIFIED, PENDING_EVIDENCE, INSUFFICIENT
    reason: str


class EventVerifier:
    """Verifies whether event evidence meets rule requirements without trusting self-reports."""

    def verify(self, event: CompetitionEvent, required_level: int = 3) -> VerificationResult:
        if event.source in {EventSource.ROBOT_COMMAND, EventSource.AUTONOMY_REPORT}:
            return VerificationResult(
                verified=False,
                level=EvidenceLevel.COMMAND_REPORTED,
                status="PENDING_EVIDENCE",
                reason="Robot/autonomy self-report alone (Level 0) is not independent verification",
            )
        if event.evidence_level < required_level:
            return VerificationResult(
                verified=False,
                level=event.evidence_level,
                status="PENDING_EVIDENCE",
                reason=f"Evidence level {int(event.evidence_level)} < required {required_level}",
            )
        if not event.evidence_refs:
            return VerificationResult(
                verified=False,
                level=event.evidence_level,
                status="INSUFFICIENT",
                reason="Missing evidence_refs for verified claim",
            )
        return VerificationResult(
            verified=True,
            level=event.evidence_level,
            status="VERIFIED",
            reason="Independent evidence requirements satisfied",
        )
