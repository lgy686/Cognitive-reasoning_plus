"""Join archived lead-zero anchor probabilities to their raw window end states."""
import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd
from .dataset import KEY, PROB, STATE, check_prob, digest


def read_pair(entry: dict, degradation: str) -> tuple:
    metrics = json.loads(Path(entry["metrics"]).read_text(encoding="utf-8-sig"))
    if metrics.get("lead_seconds") != 0:
        raise ValueError("A documented lead-zero evaluation is required")
    with np.load(entry["windows"],allow_pickle=False) as w, np.load(entry["scores"],allow_pickle=False) as s:
        keys = KEY + ["degrad_id","anchor"]
        def metadata(archive):
            return pd.DataFrame({k:archive[k] for k in keys})
        raw = metadata(w)
        scored = metadata(s)
        index = w["index"]
        if (np.any(index > w["anchor"][:,None]) or not np.all(index[:,-1] == w["anchor"])
                or not np.all(w["point_mask"][:,-1] == 1)):
            raise ValueError("Window does not end at the valid anchor")
        state = w["state"]
        if state.ndim != 3 or state.shape[-1] != 6:
            raise ValueError("Expected unnormalized LVLH [N,T,6]")
        raw[STATE] = state[:,-1,:]
        prob = s["class_probabilities"]
        if prob.shape != (len(scored),5):
            raise ValueError("Invalid score shape")
        check_prob(prob)
        scored[PROB] = prob
        raw = raw[raw.degrad_id.eq(degradation)]
        scored = scored[scored.degrad_id.eq(degradation)]
        joined = scored.merge(raw,on=keys,validate="one_to_one")
        if len(joined) != len(scored) or joined.empty:
            raise ValueError("Missing archived state for scored anchors")
        joined["input_end_s"] = joined.t_s
        return joined.drop(columns="anchor"), (metrics.get("checkpoint_sha256"), metrics.get("normalization_stats_sha256"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    args = parser.parse_args()
    cfg = json.loads(args.manifest.read_text(encoding="utf-8-sig"))
    frames, hashes, models = [], {}, set()
    for entry in cfg["parts"]:
        for key in ("metrics","windows","scores"):
            hashes[entry[key]] = digest(Path(entry[key]))
        table, model = read_pair(entry,cfg["degradation"])
        models.add(model)
        frames.append(table)
    if len(models)!=1 or any(not value for value in next(iter(models))):
        raise ValueError("Require one frozen checkpoint and normalizer across parts")
    checkpoint, normalizer = models.pop()
    table = pd.concat(frames,ignore_index=True)
    if table.duplicated(KEY).any():
        raise ValueError("Duplicate anchors across archives")
    args.out.mkdir(parents=True,exist_ok=False)
    table.to_csv(args.out/"prefix.csv",index=False)
    (args.out/"upstream_provenance.json").write_text(json.dumps(dict(
        files=hashes,manifest=cfg,checkpoint_sha256=checkpoint,normalization_stats_sha256=normalizer,
        exporter_sha256=digest(Path(__file__))),indent=2),encoding="utf-8")


if __name__ == "__main__":
    main()
