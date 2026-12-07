"""离线重复试验计数转为候选行为经验支持率；每个候选的分母均需显式记录。"""
import argparse
from pathlib import Path
import json
import numpy as np
from .dataset import KEY, csv, digest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--counts",type=Path,required=True)
    parser.add_argument("--protocol",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    args = parser.parse_args()
    data = csv(args.counts)
    keys = KEY + ["horizon_s","budget_kmps"]
    required = keys + ["candidate","trials","supported"]
    if data.empty or data[required].isna().any().any() or data.duplicated(keys+["candidate"]).any():
        raise ValueError("Missing or duplicate support record")
    counts = data[["trials","supported"]].to_numpy(float)
    if (not np.isfinite(counts).all() or (counts != np.floor(counts)).any() or
        (counts[:,0]<=0).any() or (counts[:,1]<0).any() or (counts[:,1]>counts[:,0]).any()):
        raise ValueError("Invalid trial counts")
    if not data.candidate.isin(range(5)).all() or not data.groupby(keys).size().eq(5).all():
        raise ValueError("All five candidates need independent support evidence")
    if len(data[["horizon_s","budget_kmps"]].drop_duplicates())!=1:
        raise ValueError("Use one horizon and budget per archive")
    data["rate"] = data.supported/data.trials
    table = data.pivot(index=keys,columns="candidate",values="rate")
    table.columns = [f"r{int(c)}" for c in table.columns]
    protocol = json.loads(args.protocol.read_text(encoding="utf-8-sig"))
    for field in ("dynamics","capability_definition","sampling","success_definition","independence","version"):
        if not protocol.get(field):
            raise ValueError(f"Missing support protocol field {field}")
    args.out.mkdir(parents=True,exist_ok=False)
    table.to_csv(args.out/"support.csv")
    (args.out/"support_provenance.json").write_text(json.dumps(dict(protocol=protocol,
        counts_sha256=digest(args.counts),code_hash=digest(Path(__file__))),indent=2),encoding="utf-8")


if __name__ == "__main__":
    main()
