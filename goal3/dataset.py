"""Read-only adapter for behavior-v2 archives. Features never use a future event in observed mode."""
from collections import Counter
from pathlib import Path
import hashlib
import json

import numpy as np
import pandas as pd

PROB = [f"p{i}" for i in range(5)]
STATE = [f"rel_pos_{a}_km" for a in "xyz"] + [f"rel_vel_{a}_kmps" for a in "xyz"]
KEY = ["scene_id", "pair_id", "t_s"]
ROLES = {"train", "validation", "calibration", "test"}


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path, dtype={"scene_id": str, "pair_id": str, "group_id": str})


def check_prob(values: np.ndarray) -> None:
    if not np.isfinite(values).all() or (values < 0).any() or not np.allclose(values.sum(axis=1), 1, atol=1e-5):
        raise ValueError("Invalid five-class probability vector")


def prepare(cfg: dict, files: dict) -> tuple:
    base = Path(cfg["archive"])
    def source(path):
        path = Path(path)
        files[str(path)] = digest(path)
        return path

    ledger = csv(source(cfg["ledger"]))
    if ledger.empty or ledger.isna().any().any() or ledger.scene_id.duplicated().any():
        raise ValueError("Incomplete or duplicate scene ledger")
    if set(ledger.role) != ROLES or ledger.groupby("group_id").role.nunique().max() != 1:
        raise ValueError("Four disjoint group roles required")
    mode = cfg["mode"]
    if mode not in {"oracle", "observed"}:
        raise ValueError("mode must be oracle or observed")
    observed = mode == "observed"
    prefix = {}
    if observed:
        if cfg.get("event_history", "argmax") not in {"argmax","prefix_events"}:
            raise ValueError("Unknown event history definition")
        if not ledger.lineage_status.eq("verified").all():
            raise ValueError("Verify trajectory-family grouping before observed runs")
        if not ledger.loc[ledger.role != "train", "upstream_use"].eq("unseen").all():
            raise ValueError("Held-out scenes must be unseen by the upstream pipeline")
        evidence = json.loads(source(cfg["upstream_provenance"]).read_text(encoding="utf-8-sig"))
        checkpoint = evidence["checkpoint_sha256"]
        if len(checkpoint) != 64 or any(c not in "0123456789abcdef" for c in checkpoint.lower()):
            raise ValueError("Missing frozen upstream checkpoint digest")
        p = csv(source(cfg["prefix_csv"]))
        if cfg.get("test_prefix_csv"):
            test_ids = set(ledger.loc[ledger.role.eq("test"), "scene_id"])
            shifted = csv(source(cfg["test_prefix_csv"]))
            other = json.loads(source(cfg["test_upstream_provenance"]).read_text(encoding="utf-8-sig"))
            if other["checkpoint_sha256"] != checkpoint:
                raise ValueError("Test condition uses a different frozen classifier")
            p = pd.concat([p[~p.scene_id.isin(test_ids)], shifted[shifted.scene_id.isin(test_ids)]])
        if p.empty or p[KEY].isna().any().any() or p.duplicated(KEY).any():
            raise ValueError("Expect one degradation and unique timestamp per stream")
        test_condition = cfg.get("test_degradation", cfg["degradation"])
        if not np.isfinite(cfg["max_age_s"]) or cfg["max_age_s"] < 0:
            raise ValueError("Invalid maximum observation age")
        expected = ledger.set_index("scene_id").role.map(
            lambda role: test_condition if role == "test" else cfg["degradation"])
        p = p.loc[p.scene_id.isin(expected.index)]
        if not p.degrad_id.eq(p.scene_id.map(expected)).all():
            raise ValueError("Unexpected observation condition")
        if not np.isfinite(p[STATE + ["t_s", "input_end_s"]]).all().all() or (p.input_end_s > p.t_s).any():
            raise ValueError("Nonfinite state or future-dependent prefix")
        check_prob(p[PROB].to_numpy())
        prefix = {key: g.sort_values("t_s") for key, g in p.groupby(KEY[:2])}
    idx = csv(source(base / "index.csv"))
    idx = idx[idx.degradation_id.eq("clean")]
    if idx.duplicated(KEY[:2]).any() or not set(ledger.scene_id) <= set(idx.scene_id):
        raise ValueError("Invalid clean index or unknown ledger scene")
    times = cfg["anchor_seconds"]
    horizon = cfg["horizon_s"]
    if not times or len(set(times)) != len(times) or not all(np.isfinite(times)) or min(times) < 0 or not np.isfinite(horizon) or horizon <= 0:
        raise ValueError("Invalid anchor grid or horizon")
    rows, excluded = [], Counter()
    for item in ledger.itertuples():
        stem = base / "scenes" / f"scene_{int(item.scene_id):04d}"
        meta = json.loads(source(str(stem) + "_meta.json").read_text(encoding="utf-8-sig"))
        if str(meta["scene_id"]) != item.scene_id:
            raise ValueError("Metadata scene mismatch")
        dt = float(meta["dynamics"]["dt"])
        if not np.isfinite(dt) or dt <= 0:
            raise ValueError("Invalid archive clock")
        events = csv(source(str(stem) + "_events.csv"))
        for entry in idx[idx.scene_id.eq(item.scene_id)].itertuples():
            g = events[events.pair_id.eq(entry.pair_id)].sort_values("start_s")
            if not np.isfinite(g[["start_s","end_s"]]).all().all() or not g.behavior_id.isin(range(5)).all():
                raise ValueError("Invalid event truth")
            starts, ends, labels = (g[col].to_numpy() for col in ["start_s","end_s","behavior_id"])
            last = (entry.n_truth_steps - 1) * dt
            if np.any(starts > ends) or np.any(starts[1:] <= ends[:-1]) or np.any(ends > last) or np.any(starts < 0):
                raise ValueError("Overlapping events or incompatible truth clock")
            stream = prefix.get((item.scene_id, entry.pair_id))
            for t in times:
                def omit(reason):
                    excluded[(item.role, item.scene_id, reason)] += 1
                if t + horizon > last:
                    omit("right_censored")
                    continue
                j = starts.searchsorted(t, side="right") - 1
                if j < 0 or ends[j] < t:
                    omit("ambiguous_origin")
                    continue
                current = int(labels[j])
                future = labels[(starts > t) & (starts <= t + horizon) & (labels != current)]
                target = int(future[0]) if len(future) else current
                if observed:
                    history = stream[stream.t_s <= t] if stream is not None else None
                    if history is None or history.empty or t - history.t_s.iloc[-1] > cfg["max_age_s"]:
                        omit("missing_prefix")
                        continue
                    p_now = history[PROB].iloc[-1].to_numpy(float)
                    pred = history[PROB].to_numpy().argmax(axis=1)
                    changes = np.flatnonzero(pred[1:] != pred[:-1]) + 1
                    start = int(changes[-1]) if len(changes) else 0
                    previous = int(pred[start-1]) if start else -1
                    age = t - history.t_s.iloc[start]
                    if cfg.get("event_history", "argmax") == "prefix_events":
                        snapshot = history.iloc[-1]
                        start_s = float(snapshot.event_start_s)
                        prior_class = float(snapshot.previous_behavior_id)
                        if (not 0 <= start_s <= snapshot.t_s or prior_class not in range(-1,5)):
                            raise ValueError("Invalid causal event snapshot")
                        previous = int(prior_class)
                        age = t - start_s
                    state = history[STATE].iloc[-1].to_dict()
                else:
                    p_now = np.eye(5)[current]
                    previous = int(labels[j-1]) if j else -1
                    age = t - starts[j]
                    state = {}
                rows.append(dict(scene_id=item.scene_id, group_id=item.group_id, role=item.role,
                                 pair_id=entry.pair_id, t_s=t, target=target, changed=target != current,
                                 previous=previous, duration_s=age, **dict(zip(PROB,p_now)), **state))
    frame = pd.DataFrame(rows)
    if frame.empty or set(frame.role) != ROLES:
        raise ValueError(f"Missing eligible split. Exclusions: {excluded}")
    return frame, [dict(role=k[0], scene_id=k[1], reason=k[2], n=v) for k,v in excluded.items()]
