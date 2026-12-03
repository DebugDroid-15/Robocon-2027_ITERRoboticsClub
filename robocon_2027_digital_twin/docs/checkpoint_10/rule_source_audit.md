# Checkpoint 10 — Official Rule Source Audit

## 1. Audit Summary
All files in `C:\3D Projects\AutoRobo\Robocon` and `C:\3D Projects\AutoRobo\robocon_2027_digital_twin` were inspected before implementing `mustika_referee`.

| Source Filename | Location | Version | Availability | Relevant Section | Extracted Rule / Fact | Interpretation | Provenance Classification | Unresolved Questions |
|---|---|---|---|---|---|---|---|---|
| Official Rulebook V1.1 PDF | Expected in `Robocon/` | V1.1 | **MISSING** | N/A | Unavailable locally | Cannot verify official scoring points, penalties, or match rules | `UNRESOLVED` | Official scoring table, penalty schedule, match phases, tie-breakers |
| Official Field Appendix V1.1 PDF | Expected in `Robocon/` | V1.1 | **MISSING** | N/A | Unavailable locally | Exact official zone coordinates and tolerances unverified | `UNRESOLVED` | Official zone bounds and placement tolerances |
| TEAM-BR PDF | Expected in `Robocon/` | N/A | **MISSING** | N/A | Unavailable locally | BR-27 competition-specific constraints unverified | `UNRESOLVED` | Official BR-27 competition restrictions |
| TEAM-RATIONALE PDF | Expected in `Robocon/` | N/A | **MISSING** | N/A | Unavailable locally | Design rationale & competition rule mapping unverified | `UNRESOLVED` | Official strategy & rule interpretations |
| `MUSTIKA_ROBOCON_2027_Antigravity_Digital_Twin_Implementation_Prompt.md` | `Robocon/` | R00 | Available | Section E3 | Arena 12 m × 12 m (`[-6, 6]`), zones (`start_red_br`, `start_red_tr`, `retry_red`, `storage_red`, `transfer_area_red`, `ground_shared_area`, `building_spot_l1_red`), Earth/Sky blocks, Mustika balls | Provides provisional arena geometry, zones, and object specs | `SOURCE_DERIVED` / `PROVISIONAL` | Cross-check against Official Rulebook V1.1 & Appendix V1.1 |
| `MUSTIKA_Robocon_120s_*.mp4` (3 videos) | `Robocon/` | N/A | Available | Video titles / visual | 120 s match sequence, ramp deliveries, BR stairs, victory spins | Suggests 120 s practice match duration as a provisional test value | `PROVISIONAL` | Official Rulebook match duration, phase splits, and countdown rules |
| `arena_zones.yaml` & `game_object_registry.yaml` | `src/mustika_arena/config/` | CP5 | Available | Full files | 7 provisional Red/Shared zones; `earth_block`, `sky_block`, `mustika_ball` | Reused directly as CP5 game-state & zone registry | `PROVISIONAL` | Blue-side zones and official scoring triggers |

## 2. Mandatory Rule Governance Policy
1. **No Official Points or Penalties Invented:** Because Rulebook V1.1, Field Appendix V1.1, TEAM-BR, and TEAM-RATIONALE PDFs are **MISSING**, all official competition scoring rules remain `DISABLED` / `UNRESOLVED`, and official score calculation displays `OFFICIAL SCORING UNAVAILABLE`.
2. **Provisional Test Ruleset Separation:** Software-testing rules (used for deterministic validation of the scoring, penalty, and referee pipelines) are explicitly classified `PROVISIONAL` and isolated in a separate `provisional_test` ruleset that can never silently promote to `OFFICIAL_VERIFIED`.
3. **Zero Modification of `Robocon/`:** Original source directory remains immutable.
