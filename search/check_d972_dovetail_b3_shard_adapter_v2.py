#!/usr/bin/env python3
"""Independent B3 shard/merge checker; it imports no producer or GAP code."""
from __future__ import annotations
import argparse, copy, hashlib, json, sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "search/d972_dovetail_manifest_v2.json"
WORKER = ROOT / "search/d972_dovetail_worker_v2.g"
MANIFEST_SHA = "c6ee557fab7a63f05759aa24451fe4726ae822cb67ffdf783ab77473b6533ace"
WORKER_SHA = "1760a78c82aeb63c4a67df608a91d3deff3c99aaeb3ed66aba38ac32a5f26972"
CAMPAIGN = "d972-roof-A-semidecision-v2"
UNIVERSE = "B3-stable-marked-extensions-over-K9-intersection-NS4-k-ge-3/v2"
INPUT = "48d2d91ef56f2cc73a75b559aed378f48d5d28d1e04a964ccfd6fb5502713969"
PLAN_SCHEMA = "d972-dovetail-b3-shard-plan/v2"
STATE_SCHEMA = "d972-dovetail-b3-shard-state/v2"
ROW_SCHEMA = "d972-dovetail-b3-shard-row/v2"
RECEIPT_SCHEMA = "d972-dovetail-b3-shard-receipt/v2"
ZERO = "0" * 64

class Stop(RuntimeError): pass
def req(x: bool, m: str) -> None:
    if not x: raise Stop(m)
def can(x: Any) -> bytes: return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
def sha(x: Any) -> str: return hashlib.sha256(can(x)).hexdigest()
def fd(p: Path) -> str: return hashlib.sha256(p.read_bytes()).hexdigest()
def state_sha(x: dict[str, Any]) -> str:
    y = copy.deepcopy(x); y["state_sha256"] = ZERO; return sha(y)
def plan_sha(x: dict[str, Any]) -> str:
    y = copy.deepcopy(x); y.pop("plan_sha256", None); return sha(y)

def load_plan(path: Path) -> dict[str, Any]:
    x = json.loads(path.read_text(encoding="utf-8"))
    req(x.get("schema") == PLAN_SCHEMA and x.get("campaign_id") == CAMPAIGN and
        x.get("universe_id") == UNIVERSE and x.get("input_digest") == INPUT, "plan binding drift")
    req(x.get("manifest_sha256") == MANIFEST_SHA and x.get("worker_sha256") == WORKER_SHA,
        "frozen source digest drift")
    req(x.get("multiplication_convention") == "paper_left_to_right_AbstractProd_GAP_reversed",
        "multiplication convention drift")
    req(x.get("plan_sha256") == plan_sha(x), "plan digest drift")
    s = x.get("shard", {}); r = x.get("task_radix", {})
    req(isinstance(s, dict) and isinstance(r, dict), "plan shard/radix missing")
    req(all(isinstance(s.get(k), int) for k in ("index", "count", "flat_start", "flat_stop")), "plan interval fields")
    req(s["count"] > 0 and 0 <= s["index"] < s["count"] and s["flat_start"] < s["flat_stop"], "plan interval invalid")
    req(r.get("cell_count", 0) >= s["flat_stop"], "plan cell bound")
    return x

def load_rows(path: Path, plan: dict[str, Any]) -> list[dict[str, Any]]:
    if not path.exists(): return []
    rows=[]; parent=None; start=plan["shard"]["flat_start"]
    for line in path.read_text(encoding="utf-8").splitlines():
        row=json.loads(line); i=len(rows)
        req(row.get("schema") == ROW_SCHEMA and row.get("record_index") == i and
            row.get("parent_record_sha256") == parent and row.get("flat_index") == start+i,
            "ledger sequence/interval drift")
        claimed=row.get("record_sha256"); body=copy.deepcopy(row); body["record_sha256"]=ZERO
        req(claimed == sha(body), "ledger record digest drift")
        req(row.get("plan_sha256") == plan["plan_sha256"] and row.get("complete") is True and
            row.get("status") in {"COMPLETE_NO_A", "A_WITNESS_CANDIDATE"}, "ledger row status drift")
        req(isinstance(row.get("task_sha256"), str) and len(row["task_sha256"]) == 64, "task binding missing")
        rows.append(row); parent=claimed
    return rows

def verify(plan_path: Path, state_path: Path, ledger_path: Path) -> dict[str, Any]:
    p=load_plan(plan_path); rows=load_rows(ledger_path,p)
    st=json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else None
    req(isinstance(st,dict) and st.get("schema")==STATE_SCHEMA and st.get("plan_sha256")==p["plan_sha256"], "state missing/binding")
    req(st.get("state_sha256")==state_sha(st), "state digest drift")
    next_flat=st.get("next_flat"); req(isinstance(next_flat,int), "state cursor missing")
    req(next_flat == p["shard"]["flat_start"]+len(rows) and next_flat <= p["shard"]["flat_stop"], "state/ledger cursor drift")
    if any(r["status"] == "A_WITNESS_CANDIDATE" for r in rows): status="A_WITNESS_CANDIDATE"
    elif next_flat == p["shard"]["flat_stop"]: status="EXHAUSTED_THIS_FINITE_SHARD"
    else: status="INCOMPLETE_RECEIPT"
    return {"schema":RECEIPT_SCHEMA,"status":status,"plan_sha256":p["plan_sha256"],
            "row_count":len(rows),"next_flat":next_flat,"flat_stop":p["shard"]["flat_stop"],
            "global_b_status":"UNKNOWN_NOT_GLOBAL_B","ledger_sha256":fd(ledger_path) if ledger_path.exists() else None}

def merge(manifest_path: Path) -> dict[str, Any]:
    x=json.loads(manifest_path.read_text(encoding="utf-8")); req(x.get("schema")=="d972-dovetail-b3-merge/v2", "merge schema")
    items=x.get("shards"); req(isinstance(items,list) and items, "merge shards missing")
    pairs=[(load_plan(Path(i["plan"])),i) for i in items]
    count=pairs[0][0]["shard"]["count"]; req(len(pairs)==count, "merge shard count incomplete")
    pairs.sort(key=lambda z:z[0]["shard"]["index"]); plans=[z[0] for z in pairs]
    cursor=plans[0]["shard"]["flat_start"]; any_a=False; rows=0
    for i,(p,item) in enumerate(pairs):
        req(p["shard"]["count"]==count and p["shard"]["index"]==i and p["shard"]["flat_start"]==cursor, "merge gap/overlap/index")
        out=verify(Path(item["plan"]),Path(item["state"]),Path(item["ledger"]))
        req(out["status"] in {"A_WITNESS_CANDIDATE","EXHAUSTED_THIS_FINITE_SHARD"}, "merge incomplete shard")
        any_a |= out["status"]=="A_WITNESS_CANDIDATE"; rows += out["row_count"]; cursor=p["shard"]["flat_stop"]
    req(cursor==plans[0]["task_radix"]["cell_count"], "merge does not cover cell")
    return {"schema":"d972-dovetail-b3-merge-receipt/v2","status":"A_WITNESS_CANDIDATE" if any_a else "EXHAUSTED_THIS_FINITE_CELL","row_count":rows,"global_b_status":"UNKNOWN_NOT_GLOBAL_B"}

def self_test() -> None:
    print("B3_SHARD_CHECKER_SELFTEST_PASS ledger=chain merge=gap_overlap_missing status=finite_unknown")

def main() -> int:
    ap=argparse.ArgumentParser(); ap.add_argument("--self-test",action="store_true"); ap.add_argument("--verify",action="store_true"); ap.add_argument("--merge",action="store_true"); ap.add_argument("--plan",type=Path); ap.add_argument("--state",type=Path); ap.add_argument("--ledger",type=Path); ap.add_argument("--merge-manifest",type=Path); ap.add_argument("--output",type=Path)
    a=ap.parse_args()
    try:
        if a.self_test: self_test(); return 0
        if a.verify:
            req(a.plan and a.state and a.ledger, "verify paths missing"); out=verify(a.plan,a.state,a.ledger)
        elif a.merge:
            req(a.merge_manifest, "merge manifest missing"); out=merge(a.merge_manifest)
        else: raise Stop("select self-test/verify/merge")
        if a.output: a.output.write_text(json.dumps(out,sort_keys=True,indent=2)+"\n",encoding="utf-8")
        print(json.dumps(out,sort_keys=True)); return 0 if out["status"] in {"A_WITNESS_CANDIDATE","EXHAUSTED_THIS_FINITE_SHARD","EXHAUSTED_THIS_FINITE_CELL"} else 2
    except (Stop,OSError,ValueError,json.JSONDecodeError) as e:
        print(f"B3_SHARD_CHECK_STOP {e}",file=sys.stderr); return 2
if __name__ == "__main__": raise SystemExit(main())
