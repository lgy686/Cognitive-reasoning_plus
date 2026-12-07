from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import json
from goal3.dataset import prepare


class ArchiveTests(unittest.TestCase):
    def test_horizon_gap_right_censor_and_previous(self):
        with TemporaryDirectory() as root:
            base = Path(root)
            scenes = base/"scenes"
            scenes.mkdir()
            ledger = ["scene_id,group_id,role,lineage_status,upstream_use"]
            index = ["scene_id,pair_id,degradation_id,n_truth_steps"]
            for i,role in enumerate(["train","validation","calibration","test"]):
                ledger.append(f"{i},g{i},{role},provisional,unused")
                index.append(f"{i},P,clean,11")
                stem = scenes/f"scene_{i:04d}"
                Path(str(stem)+"_events.csv").write_text(
                    "pair_id,event_id,behavior_id,start_s,end_s\nP,0,1,0,2\nP,1,1,4,5\nP,2,4,6,10\n")
                Path(str(stem)+"_meta.json").write_text(json.dumps(dict(scene_id=i,dynamics=dict(dt=1))))
            (base/"index.csv").write_text("\n".join(index))
            (base/"ledger.csv").write_text("\n".join(ledger))
            frame, excluded = prepare(dict(archive=base,ledger=base/"ledger.csv",mode="oracle",
                                            horizon_s=2,anchor_seconds=[1,3,4,9]),{})
            self.assertEqual(set(frame[frame.t_s==1].target),{1})
            self.assertEqual(set(frame[frame.t_s==4].target),{4})
            self.assertEqual(set(frame[frame.t_s==4].previous),{1})
            self.assertEqual(sum(r["n"] for r in excluded),8)
