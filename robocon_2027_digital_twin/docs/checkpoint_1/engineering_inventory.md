# Engineering Inventory — Checkpoint 1

## Inventory Files
- [BR Robot Inventory](file:///c:/3D%20Projects/AutoRobo/robocon_2027_digital_twin/data/inventory/br/robot_inventory.yaml)
- [TR Robot Inventory](file:///c:/3D%20Projects/AutoRobo/robocon_2027_digital_twin/data/inventory/tr/robot_inventory.yaml)
- [BR Component Registry](file:///c:/3D%20Projects/AutoRobo/robocon_2027_digital_twin/data/inventory/br/component_registry.yaml)
- [TR Component Registry](file:///c:/3D%20Projects/AutoRobo/robocon_2027_digital_twin/data/inventory/tr/component_registry.yaml)
- [Master Parameter Registry](file:///c:/3D%20Projects/AutoRobo/robocon_2027_digital_twin/data/parameters/parameter_registry.yaml)

## Provenance Rules Enforced
1. CAD-card masses (BR `106.2083 kg`, TR `97.0098 kg`) are recorded strictly as `card_mass_kg_diagnostic` and never promoted to `physical_mass_kg` (which remains `null` / `UNRESOLVED`).
2. All 12 initial entries in `parameter_registry.yaml` pass `parameter.schema.json` and `mustika_engineering.provenance.load_parameter_registry`.
3. Discrepancies (BR wheel joint axis `(0,0,1)` vs horizontal shaft bores; TR pattern failures; RMCS-2253 24V vs 11–15V mismatch) remain explicitly documented.
