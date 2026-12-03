# Dynamics Reference

- **Linear/Angular Velocity:** $v = \omega r$, $\omega = v / r$ (`m/s`, `rad/s`). Assumes pure rolling.
- **Braking Stopping Distance:** $s = v t_d + \frac{v^2}{2 a_{\text{br}}}$ (`m`), where $t_d$ (`s`) is reaction/watchdog latency and $a_{\text{br}} > 0$ (`m/s^2`).
- **Forces:** $F = m a$ (`N`), $F_{\text{fric,max}} = \mu N$ (`N`), $F_g = m g \sin\theta$ (`N`).
- **Torques & Inertia:** $\tau = F r$ (`N*m`), $\tau = I \alpha$ (`N*m`), $I_{\text{cyl}} = \frac{1}{2} m r^2$ (`kg*m^2`), $I_{\text{box},xx} = \frac{1}{12} m (y^2 + z^2)$.
- **Power & Energy:** $P = F v = \tau \omega$ (`W`), $KE = \frac{1}{2} m v^2$ (`J`), $PE = m g h$ (`J`).
- **Limitation:** Generic rigid-body equations only; actual BR-27/TR-27 motor torque and mass remain **unresolved**.
