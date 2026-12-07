"""文献09，10.1016/j.comnet.2026.112840，§5式6–9；组最大分数为本项目设计。"""
from decimal import Decimal, ROUND_CEILING
import numpy as np
import pandas as pd


def group_threshold(scores: np.ndarray, target: np.ndarray, groups, alpha: float) -> tuple:
    if not 0 < alpha < 1 or len(scores) == 0 or not np.isfinite(scores).all():
        raise ValueError("Invalid calibration data or alpha")
    truth = scores[np.arange(len(target)), target]
    maxima = pd.Series(truth).groupby(np.asarray(groups)).max().sort_values()
    rank = int(((len(maxima)+1)*(1-Decimal(str(alpha)))).to_integral_value(rounding=ROUND_CEILING))
    threshold = float(maxima.iloc[rank-1]) if rank <= len(maxima) else np.inf
    return threshold, rank, maxima


def top_set(prob: np.ndarray, k: int) -> np.ndarray:
    if not isinstance(k, int) or not 1 <= k <= prob.shape[1]:
        raise ValueError("Invalid top-k")
    order = np.argsort(-prob, axis=1, kind="stable")[:, :k]
    result = np.zeros_like(prob, dtype=bool)
    np.put_along_axis(result, order, True, axis=1)
    return result


def report(sets: np.ndarray, target: np.ndarray, groups) -> dict:
    hit = sets[np.arange(len(target)), target]
    sizes = sets.sum(axis=1)
    single = sizes == 1
    by_group = pd.Series(hit).groupby(np.asarray(groups)).all()
    return dict(n=len(target), group_count=len(by_group), covered_groups=int(by_group.sum()),
                simultaneous=float(by_group.mean()), coverage=float(hit.mean()), size=float(sizes.mean()),
                empty=int((sizes==0).sum()), multiple=int((sizes>1).sum()), accepted=int(single.sum()),
                refusal=float(1-single.mean()), accepted_error=float(1-hit[single].mean()) if single.any() else None,
                per_class=[dict(n=int((target==c).sum()), hits=int(hit[target==c].sum())) for c in range(5)])
