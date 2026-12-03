# Checkpoint 10 — Competition Architecture

`mustika_referee` operates independently from `mustika_autonomy` (CP9) and `mustika_control` (CP7):
- **Inputs:** CP5 `arena_zones.yaml` & `game_object_registry.yaml`, CP7 safety/E-stop events, CP8 object detections, CP9 mission reports, and ROS 2 `/br/match_events`, `/tr/match_events`.
- **Core Pipeline:** `EventCollector` -> `EventValidator` -> `EventVerifier` -> `RuleEvaluator` -> `ScoringEngine` / `PenaltyEngine` -> `RefereeEngine` -> `EventLedger` -> `MatchReplayEngine` & `match_report`.
- **Security Boundary:** Autonomy cannot directly modify scores, clear CP7 E-stop, or arm robots.
