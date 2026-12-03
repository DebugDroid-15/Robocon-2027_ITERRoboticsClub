#!/usr/bin/env python3
"""Validate all JSON Schemas (Draft 2020-12), valid/invalid fixtures, and parameter registry."""

from pathlib import Path
import json
import sys
import yaml
import jsonschema
from jsonschema import Draft202012Validator, RefResolver


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    ws_root = Path(__file__).resolve().parents[1]
    schemas_dir = ws_root / "schemas"
    fixtures_dir = ws_root / "tests" / "fixtures"

    schema_files = ["common.schema.json", "parameter.schema.json", "scenario.schema.json", "batch_result.schema.json"]
    store = {}
    for name in schema_files:
        schema_obj = load_json(schemas_dir / name)
        Draft202012Validator.check_schema(schema_obj)
        store[schema_obj["$id"]] = schema_obj
        print(f"[OK] Schema valid (Draft 2020-12): {name}")

    def make_validator(schema_name: str) -> Draft202012Validator:
        schema = store[f"https://iter-robotics.local/schemas/{schema_name}"]
        resolver = RefResolver(base_uri=schema["$id"], referrer=schema, store=store)
        return Draft202012Validator(schema, resolver=resolver, format_checker=jsonschema.FormatChecker())

    param_val = make_validator("parameter.schema.json")
    scen_val = make_validator("scenario.schema.json")
    batch_val = make_validator("batch_result.schema.json")

    valid_fx = load_json(fixtures_dir / "valid_fixtures.json")
    param_val.validate(valid_fx["valid_parameter"])
    param_val.validate(valid_fx["valid_unresolved_parameter"])
    scen_val.validate(valid_fx["valid_scenario"])
    batch_val.validate(valid_fx["valid_batch_result"])
    print("[OK] All valid fixtures accepted.")

    invalid_fx = load_json(fixtures_dir / "invalid_fixtures.json")
    for key, payload in invalid_fx.items():
        try:
            param_val.validate(payload)
            print(f"[FAIL] Invalid fixture unexpectedly accepted: {key}", file=sys.stderr)
            return 1
        except jsonschema.ValidationError:
            print(f"[OK] Invalid fixture rejected as expected: {key}")

    # Validate actual parameter_registry.yaml entries
    reg_path = ws_root / "data" / "parameters" / "parameter_registry.yaml"
    reg = yaml.safe_load(reg_path.read_text(encoding="utf-8"))
    for entry in reg.get("parameters", []):
        param_val.validate(entry)
    print(f"[OK] All {len(reg.get('parameters', []))} entries in parameter_registry.yaml validated against parameter.schema.json.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
