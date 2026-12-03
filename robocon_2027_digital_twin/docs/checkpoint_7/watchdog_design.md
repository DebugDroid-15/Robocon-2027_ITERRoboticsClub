# Watchdog Design

`Watchdog` (`src/mustika_control/mustika_control/safety.py`) monitors command freshness (`0.5 s` provisional), feedback freshness (`1.0 s` provisional), and `/clock` stall (`2.0 s` provisional). Paused simulation time (`sim_paused=True`) never triggers false command/feedback timeouts.
