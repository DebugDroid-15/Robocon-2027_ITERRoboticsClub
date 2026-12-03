"""Localization and perception accuracy evaluation metrics (Checkpoint 8)."""

import math
import numpy as np


def localization_errors(
    gt_xy_yaw: list[tuple[float, float, float]],
    est_xy_yaw: list[tuple[float, float, float]],
) -> dict[str, float]:
    """Compute MAE, RMSE, Max position error [m], and Mean/Max yaw error [rad]."""
    if len(gt_xy_yaw) != len(est_xy_yaw) or not gt_xy_yaw:
        raise ValueError("Non-empty equal-length sequences required")
    pos_errs = [math.hypot(g[0] - e[0], g[1] - e[1]) for g, e in zip(gt_xy_yaw, est_xy_yaw)]
    yaw_errs = [abs((g[2] - e[2] + math.pi) % (2 * math.pi) - math.pi) for g, e in zip(gt_xy_yaw, est_xy_yaw)]
    return {
        "mae_pos_m": float(np.mean(pos_errs)),
        "rmse_pos_m": float(np.sqrt(np.mean(np.square(pos_errs)))),
        "max_pos_m": float(np.max(pos_errs)),
        "mean_yaw_rad": float(np.mean(yaw_errs)),
        "max_yaw_rad": float(np.max(yaw_errs)),
    }


def precision_recall(tp: int, fp: int, fn: int) -> tuple[float, float]:
    prec = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    rec = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    return prec, rec
