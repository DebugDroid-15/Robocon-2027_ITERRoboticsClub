# Stability and Climbing Reference

- **Centre of Mass (`centre_of_mass.py`):** $c = \frac{\sum_i m_i p_i}{\sum_i m_i}$ (`m`).
- **Support Polygon & Margin (`support_polygon.py`, `tipping.py`):** Signed distance from projected CoM to support polygon boundary (`m`); restoring/tipping moment $M = m g d_{\text{margin}}$ (`N*m`).
- **Incline Climb (`climbing.py`):** $N = m g \cos\theta$, $F_{\parallel} = m g \sin\theta + C_{rr} N$, $F_{\max} = \mu N$, $\tau_{\text{req}} = F_{\parallel} r_{\text{wheel}}$.
- **Limitation:** Neither robot's physical mass, CG, or floor friction is verified yet; calculations do not certify climbing safety or competition route legality.
