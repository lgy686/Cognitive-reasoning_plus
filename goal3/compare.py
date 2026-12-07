"""两个冻结实验在相同测试锚点上的覆盖、大小与配对场景重采样区间。"""
import argparse
from pathlib import Path
import json
import numpy as np
from .dataset import KEY, csv, digest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("left","right","out"):
        parser.add_argument("--"+arg,type=Path,required=True)
    parser.add_argument("--method",default="logistic_cp_w0")
    parser.add_argument("--seed",type=int,default=2026)
    parser.add_argument("--draws",type=int,default=2000)
    args = parser.parse_args()
    if args.draws < 1:
        raise ValueError("Positive bootstrap draw count required")
    cols = KEY + ["group_id","target",args.method]
    def load_run(path):
        config = json.loads((path/"config.json").read_text(encoding="utf-8"))
        status = json.loads((path/"status.json").read_text(encoding="utf-8"))
        if status["status"] != "complete":
            raise ValueError("Incomplete run")
        data = csv(path/"predictions.csv")[cols].copy()
        choices = data.pop(args.method).fillna("").astype(str)
        def parse(value):
            return {int(float(k)) for k in value.split()}
        sets = choices.map(parse)
        data["coverage"] = [int(y in members) for y,members in zip(data.target,sets)]
        data["size"] = sets.map(len)
        return config,data
    a,left = load_run(args.left)
    b,right = load_run(args.right)
    if any(a[k]!=b[k] for k in ("horizon_s","anchor_seconds","alpha")):
        raise ValueError("Prespecify the same time and coverage protocol")
    paired = left.merge(right,on=KEY,validate="one_to_one",suffixes=("_a","_b"))
    if paired.empty or not paired.target_a.eq(paired.target_b).all() or not paired.group_id_a.eq(paired.group_id_b).all():
        raise ValueError("No matched cases or mismatched truth/group")
    for metric in ("coverage","size"):
        paired[metric] = paired[metric+"_b"]-paired[metric+"_a"]
    groups = paired.groupby("group_id_a")[["coverage","size"]].mean().to_numpy()
    rng = np.random.default_rng(args.seed)
    draws = np.stack([groups[rng.integers(len(groups),size=len(groups))].mean(axis=0)
                      for _ in range(args.draws)])
    result = dict(left=str(args.left),right=str(args.right),method=args.method,seed=args.seed,draws=args.draws,
                  left_n=len(left),right_n=len(right),matched_n=len(paired),groups=len(groups),
                  measures=["coverage","size"],group_mean_right_minus_left=groups.mean(axis=0).tolist(),
                  percentile_interval=np.quantile(draws,[0.025,0.975],axis=0).tolist(),
                  files={str(p/"predictions.csv"):digest(p/"predictions.csv") for p in (args.left,args.right)},
                  code_sha256=digest(Path(__file__)))
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with args.out.open("x",encoding="utf-8") as stream:
        json.dump(result,stream,indent=2,allow_nan=False)


if __name__ == "__main__":
    main()
