# Units and Conventions

All internal calculations in `mustika_engineering` use strict **SI base units**:
- Length: `m` | Mass: `kg` | Time: `s` | Angle: `rad`
- Linear velocity: `m/s` | Angular velocity: `rad/s` | Acceleration: `m/s^2`
- Force: `N` | Torque: `N*m` | Pressure: `Pa` | Power: `W` | Energy: `J`

Explicit conversion helpers (`mm_to_m`, `m_to_mm`, `deg_to_rad`, `rad_to_deg`, `rpm_to_rad_s`, `rad_s_to_rpm`, `bar_to_pa`, `pa_to_bar`, `convert_unit`) reject unknown or dimensionally incompatible units (`InvalidUnitError`). Domain validators (`require_finite`, `require_positive`, `require_non_negative`, `require_unit_interval`) raise `InvalidPhysicalValueError` on `NaN`/`Inf` or non-physical signs.
