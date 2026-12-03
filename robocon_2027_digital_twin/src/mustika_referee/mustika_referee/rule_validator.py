"""Rule validator ensuring version, provenance, and evidence invariants."""

from .rule_provenance import RuleProvenanceClassification
from .rule_registry import RuleRegistry


class RuleValidationError(ValueError):
    """Raised when a rule registry fails structural or provenance validation."""


def validate_registry(registry: RuleRegistry) -> None:
    rules = registry.all_rules()
    if not rules:
        raise RuleValidationError("RuleRegistry cannot be empty")
    for r in rules:
        if not r.rule_id or not r.rule_version:
            raise RuleValidationError(f"Rule missing rule_id or rule_version: {r}")
        r.provenance.validate(registry.ruleset_scope)
        if r.category == "scoring" and r.enabled and r.scoring_points is None:
            raise RuleValidationError(f"Enabled scoring rule '{r.rule_id}' must define scoring_points")
        if r.provenance.classification == RuleProvenanceClassification.UNRESOLVED and r.enabled:
            raise RuleValidationError(f"UNRESOLVED rule '{r.rule_id}' must remain disabled")
