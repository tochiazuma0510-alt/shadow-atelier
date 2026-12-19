#!/usr/bin/env python3
# 機械集約(採掘場 miner・裁定237)。判定ロジックは追加しない -- result.txt の
# key=value と cert JSON の生の値をそのまま並べるだけ。
import json, os, glob, hashlib

ROOT = r"C:\Users\81905\Desktop\shadow-atelier"
ART = os.path.join(ROOT, "scratchpad", "lt13a")
PLAN = os.path.join(ROOT, "mine", "jobs", "queue", "lt-count-13cells-20260801.json")

with open(PLAN, encoding="utf-8") as f:
    plan = json.load(f)

shard_dirs = sorted(glob.glob(os.path.join(ART, "mine-run-lt-count-13cells-20260801-*")))

def parse_kv(path):
    d = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if "=" in line:
                k, v = line.split("=", 1)
                d[k] = v
    return d

def sha256_of(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

shards_out = []
for d in shard_dirs:
    name = os.path.basename(d).replace("mine-run-lt-count-13cells-20260801-", "")
    result_path = os.path.join(d, "ci", "out", "result.txt")
    runlog_path = os.path.join(d, "ci", "out", "run.log")
    result = parse_kv(result_path) if os.path.isfile(result_path) else {}
    entry = {
        "shard_name": name,
        "result_txt": result,
        "run_log_bytes": os.path.getsize(runlog_path) if os.path.isfile(runlog_path) else None,
        "run_log_sha256": sha256_of(runlog_path) if os.path.isfile(runlog_path) else None,
        "cert": None,
        "cert_path": None,
        "cert_sha256": None,
    }
    cert_candidates = glob.glob(os.path.join(d, "mine", "out", "**", "*.json"), recursive=True)
    cert_candidates = [c for c in cert_candidates if "SHA256SUMS" not in c]
    if cert_candidates:
        cp = cert_candidates[0]
        with open(cp, encoding="utf-8") as f:
            cert = json.load(f)
        entry["cert"] = cert
        entry["cert_path"] = os.path.relpath(cp, ART)
        entry["cert_sha256"] = sha256_of(cp)
    shards_out.append(entry)

out = {
    "schema": "mine-collector-aggregate/v0 (miner 手作り機械集約 -- collect.py 非対応スキーマのため)",
    "job_id": "lt-count-13cells-20260801",
    "run_id": "30685662252",
    "plan_path": "mine/jobs/queue/lt-count-13cells-20260801.json",
    "shard_count_plan": len(plan["resources"]["shards"]),
    "shard_count_downloaded": len(shards_out),
    "shards": shards_out,
}

out_path = os.path.join(ROOT, "mine", "out", "lt-count-13cells-20260801_aggregate.json")
os.makedirs(os.path.dirname(out_path), exist_ok=True)
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

print("WROTE:", out_path)
print("shards:", len(shards_out))
for s in shards_out:
    v = s["result_txt"].get("verdict")
    ge = s["result_txt"].get("gap_exit_code")
    has_cert = s["cert"] is not None
    print(f"  {s['shard_name']:10s} verdict={v!s:8s} gap_exit_code={ge!s:4s} cert={'Y' if has_cert else 'N'}")
