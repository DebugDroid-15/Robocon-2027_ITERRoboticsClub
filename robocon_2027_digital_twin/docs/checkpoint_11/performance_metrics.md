# Checkpoint 11 — Performance Metrics

`PerformanceCollector` (`performance_collector.py`) extracts only measured metrics from CP6–CP10 (`actual_travelled_distance_m`, `navigation_duration_s`, `min_clearance_m`, `recovery_count`, `replanning_count`, `command_rejection_count`, `estop_activations`, `detection_confidence`, `provisional_score`, `accepted_events`) and sets `telemetry_available: false` when absent.
