# Numerical Validation Report — Synthetic Examples

All examples below are **synthetic mathematical validation cases** (not measured BR-27 or TR-27 performance).

| # | Case | Inputs | Formula | Expected | Computed | Status |
|---|---|---|---|---|---|---|
| 1 | Synthetic 4-Wheel Omni | $R_{\text{lay}}=0.28\,\text{m}$, $r=0.0381\,\text{m}$, $v_x=1.0\,\text{m/s}$ | $\omega_i = \frac{\pm 1/\sqrt{2}}{0.0381}$ | `[-18.559233, 18.559233, -18.559233, 18.559233]` rad/s | `[-18.559233, 18.559233, -18.559233, 18.559233]` | **PASS** |
| 2 | Synthetic 4-Wheel Mecanum | $L=0.354\,\text{m}, W=0.6\,\text{m}, r=0.076\,\text{m}$, $v_x=0.76$ or $v_y=0.76$ | $\omega_i = (v_x - s_i v_y)/r$ | Fwd: `[10,10,10,10]`, Strafe: `[-10,10,10,-10]` rad/s | Fwd: `[10,10,10,10]`, Strafe: `[-10,10,10,-10]` | **PASS** |
| 3 | SE(3) Transform | $R_z(90^\circ)$, $t=[1,2,0]$, $p_B=[1,0,0.5]$ | $p_A = R p_B + t$ | `[1.0, 3.0, 0.5]` m | `[1.0, 3.0, 0.5]` | **PASS** |
| 4 | Pneumatic Cylinder | $d_p=16\,\text{mm}$, $d_r=6\,\text{mm}$, $P=400\,\text{kPa}$, $\eta=0.9$ | $F = \eta P A$ | Ext: `72.3823` N, Ret: `62.2035` N | `72.3823` N, `62.2035` N | **PASS** |
| 5 | Vacuum Cup Array | $4 \times 38\,\text{mm}$, $\Delta P=50\,\text{kPa}$, $\eta=0.6$ | $F = 4 \Delta P (\pi d^2/4)$ | Ideal: `226.8230` N, Est: `136.0938` N | `226.823` N, `136.0938` N | **PASS** |
| 6 | Elevator Lifting | $m=10\,\text{kg}, a=2\,\text{m/s}^2, F_f=5\,\text{N}, v=0.5\,\text{m/s}, \eta=0.8$ | $F=m(g+a)+F_f$, $P=Fv/\eta$ | `123.0665` N, `76.9166` W | `123.0665` N, `76.9166` W | **PASS** |
| 7 | CoM & Tipping | $m=[2,2]\,\text{kg}$ at $(0,0),(1,0)$; $1\times0.6\,\text{m}$ poly | $c=\frac{\sum m_i p_i}{\sum m_i}$, $M=mgd$ | CoM `[0.5, 0.0]`, margin `0.3` m, $M=11.768$ N·m | `[0.5, 0.0]`, `0.3`, `11.768` | **PASS** |
