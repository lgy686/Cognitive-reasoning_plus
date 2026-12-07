"""离线案例核验：已存候选弧与无推力 CW 参考弧，同一 chief-LVLH 下按时刻对齐。"""
import argparse
from pathlib import Path
import json
import numpy as np
import pandas as pd
from .dataset import STATE, digest


def coast(state, mean_motion, seconds):
    """Circular chief, linearized relative dynamics; x radial, y along-track, z normal."""
    x,y,z,vx,vy,vz = state
    n = mean_motion
    u = n * seconds
    c,s = np.cos(u),np.sin(u)
    return np.column_stack(((4-3*c)*x+s*vx/n+2*(1-c)*vy/n,
                            y+6*(s-u)*x-2*(1-c)*vx/n+(4*s-3*u)*vy/n,
                            c*z+s*vz/n))


def summarize(positions, observed, times):
    distances = np.linalg.norm(positions,axis=1)
    closest = np.argmin(distances)
    return dict(n=len(times),sampled_min_km=float(distances[closest]),sampled_tca_s=float(times[closest]),
                position_rmse_km=float(np.sqrt(np.mean(np.sum((positions-observed)**2,axis=1)))),
                max_step_s=float(np.diff(times).max()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    args = parser.parse_args()
    cfg = json.loads(args.config.read_text(encoding="utf-8-sig"))
    table = pd.read_csv(cfg["arcs"])
    n = cfg["mean_motion_rad_s"]
    state = np.asarray(cfg["initial_state"],dtype=float)
    if state.shape!=(6,) or not np.isfinite(state).all() or not np.isfinite(n) or n <= 0:
        raise ValueError("Invalid relative initial condition")
    result = {}
    observed = table[table.arc.eq("observed")].sort_values("offset_s")
    times = observed.offset_s.to_numpy()
    if len(times)<2 or not np.isfinite(times).all() or min(times)<0 or np.any(np.diff(times)<=0):
        raise ValueError("Need an ordered unique observed follow-up grid")
    truth = observed[STATE[:3]].to_numpy()
    if not np.isfinite(truth).all():
        raise ValueError("Invalid observation")
    result["cw_coast"] = summarize(coast(state,n,times),truth,times)
    for name, arc in table[~table.arc.eq("observed")].groupby("arc"):
        arc = arc.sort_values("offset_s")
        p = arc[STATE[:3]].to_numpy()
        if name in result or not np.array_equal(times,arc.offset_s) or not np.isfinite(p).all():
            raise ValueError("Candidate requires same clock, frame and a unique name")
        result[name] = summarize(p,truth,times)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with args.out.open("x",encoding="utf-8") as f:
        json.dump(dict(config=cfg,archive_hash=digest(Path(cfg["arcs"])),code_hash=digest(Path(__file__)),
                       metrics=result),f,indent=2,allow_nan=False)


if __name__ == "__main__":
    main()
