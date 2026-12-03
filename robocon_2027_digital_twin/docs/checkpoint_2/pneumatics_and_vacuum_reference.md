# Pneumatics and Vacuum Reference

## 1. Pneumatics (`pneumatics/`)
- **Pressure:** $P_{\text{abs}} = P_{\text{gauge}} + P_{\text{atm}}$ (`Pa`), official ceiling $P_{\text{gauge}} \le 600\,\text{kPa}$.
- **Areas:** $A_p = \frac{\pi d_p^2}{4}$, $A_a = \frac{\pi (d_p^2 - d_r^2)}{4}$ (`m^2`).
- **Forces:** $F_{\text{ext}} = \eta P_{\text{gauge}} A_p$, $F_{\text{ret}} = \eta P_{\text{gauge}} A_a$ (`N`).
- **Limitation:** BR-27 operating pressure, tank volume, and valve flow are **unresolved**.

## 2. Vacuum Gripping (`vacuum/`)
- **Cup Area:** $A = \frac{\pi d^2}{4}$ (`m^2`).
- **Ideal Force:** $F_{\text{ideal}} = N \cdot \Delta P \cdot A$ (`N`), $\Delta P \le 101325\,\text{Pa}$.
- **Effective Estimate:** $F_{\text{est}} = \eta_{\text{seal}} F_{\text{ideal}}$ (`N`); `measured_gripping_force_n` remains `None`.
- **Leakage:** $\Delta P(t) = \Delta P(0) e^{-k t}$ (`Pa`).
- **Limitation:** TR-27 nominal 38 mm cup diameter is NOT a guaranteed effective seal area or holding-force rating.
