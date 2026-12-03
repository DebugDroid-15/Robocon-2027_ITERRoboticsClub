"""YAML rule loader for scoring and penalty rule definitions."""

from pathlib import Path
import yaml

from .rule_provenance import RuleProvenance, RuleProvenanceClassification
from .rule_registry import RuleDefinition, RuleRegistry


def load_provisional_test_registry(config_dir: Path | None = None) -> RuleRegistry:
    """Load the isolated provisional software-test ruleset (official rules remain disabled)."""
    cfg_dir = config_dir or (Path(__file__).resolve().parents[1] / "config")
    registry = RuleRegistry(ruleset_id="provisional_test_v1", ruleset_scope="provisional")

    scoring_data = yaml.safe_load((cfg_dir / "scoring_rules.yaml").read_text(encoding="utf-8"))["scoring_rules"]
    for item in scoring_data.get("official_rules", []):
        prov = item["provenance"]
        registry.register(
            RuleDefinition(
                rule_id=item["rule_id"],
                rule_version=item["rule_version"],
                category=item["category"],
                description=item["description"].strip(),
                provenance=RuleProvenance(
                    RuleProvenanceClassification(prov["classification"]),
                    prov.get("source"),
                ),
                enabled=bool(item.get("enabled", False)),
                ruleset_scope="provisional",
                required_evidence=list(item.get("required_evidence", [])),
                min_verification_level=int(item.get("min_verification_level", 3)),
                scoring_points=item.get("scoring", {}).get("points"),
            )
        )

    for item in scoring_data.get("provisional_test_rules", []):
        prov = item["provenance"]
        registry.register(
            RuleDefinition(
                rule_id=item["rule_id"],
                rule_version=item["rule_version"],
                category=item["category"],
                description=item["description"].strip(),
                provenance=RuleProvenance(
                    RuleProvenanceClassification(prov["classification"]),
                    prov.get("source"),
                ),
                enabled=bool(item.get("enabled", False)),
                ruleset_scope="provisional",
                required_evidence=list(item.get("required_evidence", [])),
                min_verification_level=int(item.get("min_verification_level", 3)),
                scoring_points=item.get("scoring", {}).get("points"),
            )
        )

    penalty_data = yaml.safe_load((cfg_dir / "penalty_rules.yaml").read_text(encoding="utf-8"))["penalty_rules"]
    for item in penalty_data.get("rules", []):
        prov = item["provenance"]
        registry.register(
            RuleDefinition(
                rule_id=item["rule_id"],
                rule_version=item["rule_version"],
                category=item["category"],
                description=item["description"].strip(),
                provenance=RuleProvenance(
                    RuleProvenanceClassification(prov["classification"]),
                    prov.get("source"),
                ),
                enabled=bool(item.get("enabled", False)),
                ruleset_scope="provisional",
                trigger_conditions=[item["trigger"]] if item.get("trigger") else [],
                required_evidence=list(item.get("required_evidence", [])),
                penalty_delta=item.get("score_delta"),
                severity=str(item.get("severity", "NONE")),
                match_state_effect=str(item.get("match_state_effect", "NONE")),
                robot_state_effect=str(item.get("robot_state_effect", "NONE")),
            )
        )

    return registry
