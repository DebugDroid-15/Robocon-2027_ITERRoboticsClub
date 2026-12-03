# Mechanism Calculations Reference

- **Belt Drive (`belt_drive.py`):** $v_{\text{belt}} = \omega r_{\text{pitch}}$, $\tau_{\text{in}} = \frac{(T_{\text{tight}}-T_{\text{slack}}) r_{\text{pitch}}}{\eta}$, $G = \frac{N_{\text{driven}}}{N_{\text{driver}}}$.
- **Pulley / Reeving (`pulley_system.py`):** $MA = n_{\text{segments}} \eta$, $F_{\text{out}} = T_{\text{in}} \cdot MA$ (explicit `supporting_segments` required).
- **Elevator (`elevator.py`):** $F_{\text{lift}} = m(g + a) + F_{\text{friction}}$ (`N`), $F_{\text{hold}} = m g$ (`N`), $P_{\text{in}} = \frac{F_{\text{lift}} v}{\eta}$ (`W`).
- **Telescopic (`telescopic_mechanism.py`):** 1-DOF clamped kinematics + $F = \eta \tau / r$.
- **Jaw Linkage (`jaw_mechanism.py`):** $F_{\text{jaw}} = \frac{\eta F_{\text{act}}}{dx_{\text{jaw}}/dx_{\text{act}}}$. Raises `UnresolvedParameterError` if linkage ratio is `None` (BR-27 16 mm cylinder linkage is unresolved).
