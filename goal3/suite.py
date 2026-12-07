"""按数据准备程度串行运行目标3实验。请从项目根目录启动。"""
import argparse
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import uuid
from datetime import datetime, timezone


def read(path):
    return Path(path).read_text(encoding="utf-8-sig")


def write_json(path, value):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suite", choices=["oracle", "main", "full"])
    parser.add_argument("--archive", help="覆盖配置中的 behavior-v2 目录")
    parser.add_argument("--oracle-config", default="configs/oracle.json")
    parser.add_argument("--observed-config", default="configs/observed.json")
    parser.add_argument("--prefix-manifest", help="先由原始 NPZ 导出观测前缀")
    parser.add_argument("--counts", default="data/trials.csv")
    parser.add_argument("--protocol", default="data/protocol.json")
    parser.add_argument("--case-config", default="data/case.json")
    parser.add_argument("--support-weight", type=float, default=0.25)
    args = parser.parse_args()
    oracle = json.loads(read(args.oracle_config))
    observed = {} if args.suite == "oracle" else json.loads(read(args.observed_config))
    if args.archive:
        oracle["archive"] = observed["archive"] = args.archive
    if args.suite == "oracle" and args.prefix_manifest:
        parser.error("oracle 队列不读取观测前缀")
    if args.suite == "full" and not (math.isfinite(args.support_weight) and args.support_weight > 0):
        parser.error("融合权重必须是有限正数")

    root = Path("outputs/suites") / (datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
                                     + "_" + uuid.uuid4().hex[:10])
    root.mkdir(parents=True, exist_ok=False)
    state = {"suite": args.suite, "status": "running", "steps": []}
    manifest = root / "queue.json"
    print(f"队列目录 {root.resolve()}", flush=True)

    def step(name, module, *arguments):
        command = [sys.executable, "-m", module, *map(str, arguments)]
        log = root / (name + ".log")
        record = {"name": name, "command": command, "log": str(log), "status": "running"}
        state["steps"].append(record)
        write_json(manifest, state)
        print(f"开始 {name}，日志 {log}", flush=True)
        with log.open("x", encoding="utf-8") as output:
            try:
                subprocess.run(command, check=True, stdout=output, stderr=subprocess.STDOUT,
                               env={**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1"})
            except BaseException as error:
                record.update(status="failed", error=str(error))
                raise
        record["status"] = "complete"
        write_json(manifest, state)
        print(f"完成 {name}", flush=True)

    def experiment(name, base, **changes):
        folder = root / name
        config_path = root / (name + ".json")
        write_json(config_path, {**base, **changes, "output": str(folder)})
        step(name, "goal3.run", "--config", config_path)
        # 各步骤拥有独立输出父目录，仅消费本队列成功生成的那次运行。
        results = list(folder.glob("*/status.json"))
        if len(results) != 1 or json.loads(read(results[0]))["status"] != "complete":
            raise RuntimeError(f"{name} 缺少唯一成功运行记录")
        return results[0].parent

    try:
        step("tests", "unittest", "discover", "-s", "tests")
        if args.suite == "oracle":
            experiment("oracle", oracle, variant="full", support_weights=[0])
            experiment("oracle_no_history", oracle, variant="no_history", support_weights=[0])
        else:
            if args.prefix_manifest:
                dest = root / "prefix"
                step("export_prefix", "goal3.export_prefix", "--manifest", args.prefix_manifest, "--out", dest)
                observed.update(prefix_csv=str(dest/"prefix.csv"),
                                upstream_provenance=str(dest/"upstream_provenance.json"))
            complete = experiment("observed", observed, variant="full", support_weights=[0])
            paired = {**observed, "cohort_sources": [str(complete/"samples.csv")], "support_weights": [0]}
            truth = experiment("oracle_matched", paired, mode="oracle", variant="full")
            no_state = experiment("observed_no_state", paired, variant="no_state")
            experiment("observed_no_history", paired, variant="no_history")
            step("paired", "goal3.compare", "--left", truth, "--right", no_state,
                 "--out", root/"paired.json")
            if args.suite == "full":
                dest = root / "support"
                step("support", "goal3.support", "--counts", args.counts, "--protocol", args.protocol,
                     "--out", dest)
                experiment("fusion", paired, variant="full", support_weights=[0, args.support_weight],
                           support_csv=str(dest/"support.csv"),
                           support_provenance=str(dest/"support_provenance.json"))
                step("case", "goal3.cases", "--config", args.case_config, "--out", root/"case.json")
    except BaseException as error:
        state.update(status="failed", error=str(error))
        raise
    else:
        state["status"] = "complete"
        print("所选队列全部完成。", flush=True)
    finally:
        write_json(manifest, state)


if __name__ == "__main__":
    main()
