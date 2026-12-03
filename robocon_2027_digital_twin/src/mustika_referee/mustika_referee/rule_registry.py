"""Versioned rule registry with activation, conflict detection, and provenance guards."""

from dataclasses import dataclass, field
from typing import Any

from .rule_provenance import ProvenanceViolationError, RuleProvenance, RuleProvenanceClassification


@dataclass
class RuleDefinition:
    rule_id: str
    rule_version: str
    category: str
    description: str
    provenance: RuleProvenance
    enabled: bool = False
    ruleset_scope: str = "provisional"  # "official" or "provisional"
    preconditions: list[str] = field(default_factory=list)
    trigger_conditions: list[str] = field(default_factory=list)
    required_evidence: list[str] = field(default_factory=list)
    min_verification_level: int = 3
    scoring_points: int | None = None
    penalty_delta: int | None = None
    severity: str = "NONE"
    match_state_effect: str = "NONE"
    robot_state_effect: str = "NONE"
    metadata: dict[str, Any] = field(default_factory=dict)


class RuleRegistry:
    """Stores versioned rules, detects conflicts, and enforces official/provisional separation."""

    def __init__(self, ruleset_id: str = "provisional_test_v1", ruleset_scope: str = "provisional") -> None:
        self.ruleset_id = ruleset_id
        self.ruleset_scope = ruleset_scope
        self._rules: dict[str, RuleDefinition] = {}

    def register(self, rule: RuleDefinition) -> None:
        rule.provenance.validate(self.ruleset_scope)
        if rule.ruleset_scope == "official" and rule.provenance.classification != RuleProvenanceClassification.OFFICIAL_VERIFIED:
            raise ProvenanceViolationError(
                f"Rule '{rule.rule_id}' with {rule.provenance.classification.value} cannot enter official ruleset"
            )
        if rule.provenance.classification in {RuleProvenanceClassification.UNRESOLVED, RuleProvenanceClassification.DISABLED} and rule.enabled:
            raise ProvenanceViolationError(f"Rule '{rule.rule_id}' with {rule.provenance.classification.value} cannot be enabled")
        existing = self._rules.get(rule.rule_id)
        if existing is not None and existing.rule_version == rule.rule_version:
            raise ValueError(f"Duplicate rule conflict: {rule.rule_id} v{rule.rule_version}")
        self._rules[rule.rule_id] = rule

    def get(self, rule_id: str) -> RuleDefinition | None:
        return self._rules.get(rule_id)

    def all_rules(self) -> list[RuleDefinition]:
        return list(self._rules.values())

    def active_rules(self, category: str | None = None) -> list[RuleDefinition]:
        return [
            r for r in self._rules.values()
            if r.enabled and (category is None or r.category == category)
        ]

    def activate(self, rule_id: str) -> None:
        rule = self._rules[rule_id]
        if rule.provenance.classification in {RuleProvenanceClassification.UNRESOLVED, RuleProvenanceClassification.DISABLED}:
            raise ProvenanceViolationError(f"Cannot activate {rule.provenance.classification.value} rule '{rule_id}'")
        rule.enabled = True

    def deactivate(self, rule_id: str) -> None:
        self._rules[rule_id].enabled = False

    def has_official_scoring(self) -> bool:
        return any(
            r.enabled
            and r.category == "scoring"
            and r.provenance.classification == RuleProvenanceClassification.OFFICIAL_VERIFIED
            for r in self._rules.values()
        )
