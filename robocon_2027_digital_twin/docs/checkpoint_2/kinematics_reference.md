# Kinematics Reference

## 1. Configurable 4-Wheel Omni-Drive (`omni_wheel.py`)
- **Formula:** $t_i^T (v + \omega_z \hat{k} \times r_i) = \gamma_i R_i \omega_i \implies \boldsymbol{\omega} = J \boldsymbol{\xi}$
- **Variables:** $t_i$ unit rolling direction, $r_i=(x_i,y_i)$ wheel position (`m`), $R_i$ wheel radius (`m`), $\gamma_i \in \{\pm 1\}$ drive sign, $\boldsymbol{\xi}=[v_x, v_y, \omega_z]^T$ (`m/s`, `m/s`, `rad/s`).
- **Assumptions/Limitations:** No-slip rolling; generic formulation. BR-27 wheel axes remain **unresolved** due to CAD `(0,0,1)` vs horizontal bore discrepancy.

## 2. Configurable 4-Wheel Mecanum-Drive (`mecanum_wheel.py`)
- **Formula:** $\omega_i = \frac{1}{R_i}\left(v_x - s_i v_y - (x_i s_i + y_i)\omega_z\right)$, with $s_i \in \{+1, -1\}$ (`FL/RR: +1`, `FR/RL: -1` in X-pattern).
- **Assumptions/Limitations:** Ideal 45° free rollers, no lateral slip. TR-27 physical roller geometry remains **unresolved** due to CAD pattern failures.

## 3. Forward Kinematics & Serial Chains (`manipulator.py`)
- **Formula:** $T_{0,n}(q) = \prod_{k=1}^n T_{\text{origin},k} T_{\text{motion},k}(q_k)$, checked against joint limits.
