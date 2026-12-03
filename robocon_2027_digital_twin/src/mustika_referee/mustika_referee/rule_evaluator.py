"""Matches validated events against active versioned scoring and penalty rules."""

from .event_collector import CompetitionEvent
from .rule_registry import RuleDefinition, RuleRegistry


class RuleEvaluator:
    """Selects matching rules for a competition event without mutating scores directly."""

    def match_scoring_rule(self, event: CompetitionEvent, registry: RuleRegistry) -> RuleDefinition | None:
        event_rule_map = {
            "PICKUP_VERIFIED": ("PROV_TEST_VERIFIED_PICKUP",),
            "PLACEMENT_VERIFIED": ("OFFICIAL_PLACEMENT_SCORE", "PROV_TEST_VERIFIED_PLACEMENT"),
        }
        candidates = event_rule_map.get(event.event_type, ())
        for rid in candidates:
            rule = registry.get(rid)
            if rule is not None and rule.enabled:
                return rule
        return None

    def match_penalty_rule(self, event: CompetitionEvent, registry: RuleRegistry) -> RuleDefinition | None:
        for rule in registry.active_rules(category="penalty"):
            if event.event_type in rule.trigger_conditions:
                return rule
        return None
