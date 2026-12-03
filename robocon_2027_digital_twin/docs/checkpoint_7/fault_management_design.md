# Fault Management Design

`FaultManager` (`src/mustika_control/mustika_control/faults.py`) tracks unique fault IDs, robot namespace, category, severity (`WARNING`, `STOP`, `CRITICAL`), timestamp, and latching. Critical faults cannot be cleared without `allow_critical=True` (explicit reset authorization).
