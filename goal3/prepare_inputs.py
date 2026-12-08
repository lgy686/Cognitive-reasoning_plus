"""定位本机 MADLEO 归档，为 goal3.export_prefix 准备输入清单。"""
import argparse
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import re


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def archive_path(value, root):
    """兼容生成端记录的其他盘符；按 output 下完整相对路径映射。"""
    path = Path(value)
    if path.is_dir():
        return path.resolve()
    parts = path.as_posix().replace("\\", "/").split("/")
    for i in range(len(parts) - 1):
        if [s.lower() for s in parts[i:i+2]] == ["behavior_sim", "output"]:
            return root.joinpath(*parts[i+2:]).resolve()
    return path.resolve()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("../madLEO/behavior_sim/output"))
    parser.add_argument("--config", type=Path, default=Path("configs/observed.json"))
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--checkpoint", help="按预定的冻结模型 SHA-256 筛选")
    args = parser.parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        parser.exit(2, f"没有找到 {root}。请用 --root 指定 MADLEO 输出目录。\n")
    cfg = read_json(args.config)
    archive = (args.archive or Path(cfg["archive"])).resolve()
    if not args.archive and not archive.is_dir():
        archive = root / archive.name
    ledger = Path(cfg["ledger"])
    issues = []
    required = set()
    index = archive / "index.csv"
    if index.is_file():
        with index.open(encoding="utf-8-sig", newline="") as stream:
            required = {r["split"] for r in csv.DictReader(stream) if r["degradation_id"] == "clean"}
    if not required:
        issues.append(f"找不到有效 clean 场景索引：{index}")
    if not ledger.is_file():
        issues.append(f"主实验另需已核查的分组台账：{ledger}")
    elif index.is_file():
        with ledger.open(encoding="utf-8-sig", newline="") as stream:
            rows = list(csv.DictReader(stream))
        ids = {r["scene_id"] for r in rows}
        with index.open(encoding="utf-8-sig", newline="") as stream:
            selected = [r for r in csv.DictReader(stream) if r["degradation_id"] == "clean" and r["scene_id"] in ids]
        required = {r["split"] for r in selected}
        if not rows or len(ids) != len(rows) or {r["scene_id"] for r in selected} != ids:
            issues.append("台账包含重复、缺失或与当前档案不符的场景编号")
        if {r["role"] for r in rows} != {"train","validation","calibration","test"} or any(
                r["lineage_status"] != "verified" or (r["role"] != "train" and r["upstream_use"] != "unseen")
                for r in rows):
            issues.append("台账的四种角色、同源核查状态或上游留出标记不完整")

    counts = Counter()
    groups = defaultdict(lambda: defaultdict(list))
    problems = []
    archives = Counter()
    for score in root.rglob("scores.npz"):
        counts["scores"] += 1
        if "smoke" in str(score.relative_to(root)).lower():
            counts["smoke"] += 1
            continue
        metrics = score.with_name("metrics.json")
        try:
            m = read_json(metrics)
            if m.get("lead_seconds") != 0:
                counts["提前量非零或未标明"] += 1
                continue
            counts["lead0"] += 1
            dataset = archive_path(m["dataset"], root)
            archives[str(dataset)] += 1
            if dataset != archive:
                continue
            key = (m["checkpoint_sha256"], m["normalization_stats_sha256"], m.get("ablation", "unknown"))
            if not all(re.fullmatch(r"[0-9a-fA-F]{64}", str(h)) for h in key[:2]):
                raise ValueError("缺少有效的模型或归一化哈希")
            if args.checkpoint and key[0] != args.checkpoint:
                continue
            split = m["split"]
            windows = archive_path(m["windows_dir"], root) / f"windows_{split}.npz"
            if not windows.is_file():
                raise FileNotFoundError(windows)
            groups[key][split].append(dict(metrics=str(metrics), scores=str(score), windows=str(windows)))
        except (OSError, ValueError, KeyError, TypeError) as err:
            problems.append(f"{metrics}: {err}")

    candidates = []
    summaries = []
    for key, splits in groups.items():
        summaries.append(dict(checkpoint=key[0], normalizer=key[1], ablation=key[2],
                              parts=dict(splits), missing_splits=sorted(required - splits.keys())))
        if required and all(len(splits.get(s, [])) == 1 for s in required):
            candidates.append([splits[s][0] for s in sorted(required)])
    data = Path("data")
    data.mkdir(exist_ok=True)
    dest = data / "prefix_manifest.json"
    if len(candidates) == 1:
        manifest = dict(degradation=cfg["degradation"], parts=candidates[0])
        if dest.exists():
            if read_json(dest) != manifest:
                issues.append(f"已有不同清单，保留原文件：{dest}")
        else:
            with dest.open("x", encoding="utf-8") as f:
                json.dump(manifest, f, ensure_ascii=False, indent=2)
            print(f"已生成路径清单 {dest}")
    else:
        issues.append("当前档案没有唯一可匹配的完整分片组合，详见报告的 groups、missing_splits 和 problems。")
    report = data / "prefix_input_check.json"
    report.write_text(json.dumps(dict(root=str(root), archive=str(archive), counts=dict(counts),
        required_splits=sorted(required), lead0_archives=dict(archives), groups=summaries,
        eligible_combinations=len(candidates), problems=problems, issues=issues),
        ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"扫描 {counts['scores']} 份概率文件；非 smoke 且明确 lead=0 的有 {counts['lead0']} 份。")
    print(f"目标档案：{archive}；可唯一组装的候选组：{len(candidates)}；报告：{report}")
    if not candidates and required:
        if not archives[str(archive)]:
            print(f"没有找到声明来源为此档案的 lead=0 评价记录；需核实的上游划分：{', '.join(sorted(required))}")
        elif summaries:
            best = min(summaries, key=lambda s: len(s["missing_splits"]))
            if best["missing_splits"]:
                print("此模型组尚未配齐的上游划分：" + ", ".join(best["missing_splits"]))
                dirs = {Path(part["windows"]).parent for parts in best["parts"].values() for part in parts}
                for split in best["missing_splits"]:
                    name = f"windows_{split}.npz"
                    found = sorted(str(d / name) for d in dirs if (d / name).is_file())
                    if found:
                        print(f"  {split}：窗口已存在，但未匹配到同组评价和概率。窗口：{found[0]}")
                    else:
                        print(f"  {split}：此组已知窗口目录未见 {name}；其他目录是否有副本待核实。")
                if not ledger.is_file():
                    print("当前按整份档案索引检查；核定实验场景后，再判断实际需要哪些上游划分。")
            else:
                print("同一划分有多份评价，需依据实验记录选定来源。")
    if problems:
        print(f"发现 {len(problems)} 条文件或元数据问题，首条：{problems[0]}")
    for issue in issues:
        print(issue)
    if issues:
        raise SystemExit(1)
    print("路径与元数据已匹配。实际数组对齐和跨场景的数据质量由导出器及实验入口核验。")


if __name__ == "__main__":
    main()
