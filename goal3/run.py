"""实验室入口：python -m goal3.run --config configs/oracle.json"""
import argparse
from datetime import datetime, timezone
import json
import platform
from pathlib import Path
import sys
import traceback
import uuid
import warnings
from importlib.metadata import version

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import confusion_matrix
from .calibration import group_threshold, report, top_set
from .dataset import KEY, csv, digest, prepare
from .models import fit


def save(path: Path, data) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False), encoding="utf-8")


def support(frame: pd.DataFrame, cfg: dict, files: dict) -> np.ndarray:
    path = Path(cfg["support_csv"])
    files[str(path)] = digest(path)
    evidence = csv(path)
    if evidence[KEY].isna().any().any() or evidence.duplicated(KEY).any():
        raise ValueError("Support must identify a unique anchor")
    if not evidence.horizon_s.eq(cfg["horizon_s"]).all() or not evidence.budget_kmps.eq(cfg["budget_kmps"]).all():
        raise ValueError("Support horizon/budget differs from protocol")
    provenance = Path(cfg["support_provenance"])
    files[str(provenance)] = digest(provenance)
    merged = frame[KEY].merge(evidence,on=KEY,how="left",validate="one_to_one",sort=False)
    values = merged[[f"r{i}" for i in range(5)]].to_numpy(float)
    if not np.isfinite(values).all() or np.any((values<0)|(values>1)):
        raise ValueError("Missing or invalid archived support")
    return values


def experiment(cfg: dict, out: Path, files: dict) -> None:
    frame, omissions = prepare(cfg, files)
    for table in cfg.get("cohort_sources", []):
        path = Path(table)
        files[str(path)] = digest(path)
        keys = KEY + ["role","group_id"]
        reference = csv(path)[keys]
        if reference.duplicated(KEY).any():
            raise ValueError("Duplicate cohort key")
        shared = frame.merge(reference,on=keys,how="left",indicator=True,validate="one_to_one")
        missing = shared.loc[shared._merge.eq("left_only")]
        for (role,scene), n in missing.groupby(["role","scene_id"]).size().items():
            omissions.append(dict(role=role,scene_id=scene,reason="outside_paired_cohort",n=int(n)))
        frame = shared.loc[shared._merge.eq("both")].drop(columns="_merge").reset_index(drop=True)
    if set(frame.role) != {"train","validation","calibration","test"}:
        raise ValueError("Paired cohort is missing a split")
    ledger = csv(Path(cfg["ledger"]))
    eligibility = ledger.merge(frame.groupby("scene_id").size().rename("eligible"),
                               on="scene_id",how="left")
    eligibility["eligible"] = eligibility.eligible.fillna(0).astype(int)
    eligibility.to_csv(out/"split.csv",index=False)
    frame.to_csv(out/"samples.csv", index=False)
    save(out/"exclusions.json", omissions)
    if cfg["variant"] == "no_state" and cfg["mode"] == "oracle":
        raise ValueError("No state channels in oracle mode")
    if len(set(frame.target[frame.role.eq("train")])) < 2:
        raise ValueError("Regression needs two or more training classes")
    probs, model, transition, history = fit(frame,cfg)
    joblib.dump(model,out/"model.joblib")
    save(out/"training.json",dict(grid=history,transition=transition.tolist(),classes=model.classes_.tolist()))
    cal = frame.role.eq("calibration").to_numpy()
    test = frame.role.eq("test").to_numpy()
    target = frame.target.to_numpy()
    records = frame.loc[test, KEY+["group_id","target","changed"]].copy()
    stats, thresholds = {}, {}
    weights = cfg["support_weights"]
    if not weights or 0 not in weights or not all(np.isfinite(weights)) or min(weights)<0:
        raise ValueError("Use a nonnegative weight grid including 0")
    reach = support(frame,cfg,files) if any(weights) else None
    for name, prob in probs.items():
        pred = prob[test].argmax(axis=1)
        matrix = confusion_matrix(target[test], pred, labels=np.arange(5))
        den = matrix.sum(axis=0) + matrix.sum(axis=1)
        f1 = np.divide(2*matrix.diagonal(), den, out=np.zeros(5), where=den>0)
        stats[name] = dict(confusion=matrix.tolist(),accuracy=float((pred==target[test]).mean()),macro_f1=float(f1.mean()))
        for i in range(5):
            records[f"{name}_p{i}"] = prob[test,i]
        methods = {"top1":top_set(prob[test],1),"topk":top_set(prob[test],cfg["top_k"])}
        for weight in (weights if name == "logistic" else [0]):
            score = 1-prob if weight==0 else 1-prob+weight*(1-reach)
            q, rank, maxima = group_threshold(score[cal],target[cal],frame.group_id[cal],cfg["alpha"])
            key = f"cp_w{weight}"
            thresholds[f"{name}_{key}"] = dict(q=float(q) if np.isfinite(q) else "infinity", rank=rank,
                                                  group_max=maxima.to_dict())
            methods[key] = score[test] <= q
        for method, sets in methods.items():
            metrics = report(sets,target[test],records.group_id)
            for changed in (True,False):
                mask = records.changed.to_numpy()==changed
                if mask.any():
                    metrics[f"changed_{changed}"] = report(sets[mask],target[test][mask],records.group_id[mask])
            if reach is not None:
                values = reach[test][sets]
                metrics["included_support_mean"] = float(values.mean()) if values.size else None
                metrics["true_support_mean"] = float(reach[test][np.arange(test.sum()),target[test]].mean())
            records[f"{name}_{method}"] = [" ".join(map(str,np.flatnonzero(row))) for row in sets]
            stats[name][method] = metrics
    records.to_csv(out/"predictions.csv",index=False)
    save(out/"thresholds.json",thresholds)
    save(out/"metrics.json",stats)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config",type=Path,required=True)
    args = parser.parse_args()
    cfg = json.loads(args.config.read_text(encoding="utf-8-sig"))
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out = Path(cfg["output"])/(stamp+"_"+uuid.uuid4().hex[:12])
    out.mkdir(parents=True,exist_ok=False)
    files = {}
    save(out/"config.json",cfg)
    save(out/"environment.json",dict(python=sys.version,platform=platform.platform(),
         packages={k:version(k) for k in ("numpy","pandas","scikit-learn","joblib")},
         code={p.name:digest(p) for p in Path(__file__).parent.glob("*.py")}))
    try:
        with warnings.catch_warnings(record=True) as captured:
            warnings.simplefilter("always")
            experiment(cfg,out,files)
        save(out/"status.json",dict(status="complete",warnings=[str(w.message) for w in captured]))
    except Exception:
        save(out/"status.json",dict(status="failed",traceback=traceback.format_exc()))
        raise
    finally:
        save(out/"sources.json",files)


if __name__ == "__main__":
    main()
