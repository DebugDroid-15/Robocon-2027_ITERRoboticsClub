# Coordinate Frame Conventions

- **ROS REP-103 Base Frame (Software Convention):** `+X` forward, `+Y` left, `+Z` up (right-handed).
- **Fusion 360 to REP-103 Rotation (`FUSION_TO_REP103_ROTATION`):** Fusion front is `-Y`; proper rotation $(x_r, y_r, z_r) = (-y_c, x_c, z_c)$, $\det(R)=+1$.
- **Rotations (`rotations.py`):** Extrinsic X-Y-Z RPY ($R = R_z(\psi) R_y(\theta) R_x(\phi)$), unit quaternions $[w, x, y, z]$ with $w \ge 0$, validated for orthogonality ($R^T R = I$) and $\det(R)=+1$.
- **SE(3) Transforms (`transformations.py`):** $T_{AB} = \begin{bmatrix} R_{AB} & p_{AB} \\ 0 & 1 \end{bmatrix}$ maps points in frame $B$ to frame $A$: $p_A = R_{AB} p_B + p_{AB}$.
