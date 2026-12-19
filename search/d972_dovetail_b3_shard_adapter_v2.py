#!/usr/bin/env python3
"""B3-only finite shard adapter for the frozen D972 v2 worker.

This adapter deliberately does not import the v3 producer, typed-promotion
files, or any B4 object.  A staged cell and half-open plan are the authority;
the frozen v2 GAP worker is invoked once per finite candidate.  A timeout or
bad worker envelope is never converted into shard exhaustion.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "search" / "d972_dovetail_manifest_v2.json"
WORKER = ROOT / "search" / "d972_dovetail_worker_v2.g"
V1_WORKER = ROOT / "search" / "d972_dovetail_worker_v1.g"
COMMON = ROOT / "search" / "week3-battery-common.g"
CHECKER = ROOT / "search" / "check_d972_dovetail_b3_shard_adapter_v2.py"
CAMPAIGN = "d972-roof-A-semidecision-v2"
UNIVERSE = "B3-stable-marked-extensions-over-K9-intersection-NS4-k-ge-3/v2"
INPUT_DIGEST = "48d2d91ef56f2cc73a75b559aed378f48d5d28d1e04a964ccfd6fb5502713969"
MANIFEST_SHA = "c6ee557fab7a63f05759aa24451fe4726ae822cb67ffdf783ab77473b6533ace"
WORKER_SHA = "1760a78c82aeb63c4a67df608a91d3deff3c99aaeb3ed66aba38ac32a5f26972"
V1_WORKER_SHA = "f9ad3f8f71dc5af3d20dbef66dc6a25c79a50393be55767c0fb9f077d46994e8"
COMMON_SHA = "aadf1afa5e1a171d10d0aa1f9657e823cad669b960e08da7b9e7618f2ea4f998"
PLAN_SCHEMA = "d972-dovetail-b3-shard-plan/v2"
STATE_SCHEMA = "d972-dovetail-b3-shard-state/v2"
ROW_SCHEMA = "d972-dovetail-b3-shard-row/v2"
RECEIPT_SCHEMA = "d972-dovetail-b3-shard-receipt/v2"
ZERO = "0" * 64


class Stop(RuntimeError):
    pass


def canonical(x: Any) -> bytes:
    return json.dumps(x, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")


def digest(x: Any) -> str:
    return hashlib.sha256(canonical(x)).hexdigest()


def file_digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(ok: bool, message: str) -> None:
    if not ok:
        raise Stop(message)


def integer(x: Any, name: str, minimum: int = 0) -> int:
    require(isinstance(x, int) and not isinstance(x, bool) and x >= minimum,
            f"{name} must be integer >= {minimum}")
    return x


def atomic(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(prefix=path.name + ".", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(value, stream, ensure_ascii=True, sort_keys=True, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(name, path)
    finally:
        try:
            os.unlink(name)
        except FileNotFoundError:
            pass


def balanced(total: int, count: int, index: int) -> tuple[int, int]:
    total = integer(total, "total", 1)
    count = integer(count, "shard_count", 1)
    index = integer(index, "shard_index")
    require(count <= total and index < count, "invalid nonempty shard index")
    q, r = divmod(total, count)
    start = index * q + min(index, r)
    stop = start + q + (1 if index < r else 0)
    require(start < stop <= total, "empty/out-of-range balanced shard")
    return start, stop


def radices(cell: dict[str, Any]) -> dict[str, int]:
    k = integer(cell.get("k"), "cell.k", 1)
    relators = integer(cell.get("relator_count"), "cell.relator_count", 1)
    aut = integer(cell.get("aut_count"), "cell.aut_count", 1)
    out = {
        "k": k, "relator_count": relators, "automorphism_count": aut,
        "automorphism_pair_count": aut * aut,
        "defect_count": k ** relators,
        "lift_pair_count": k * k,
    }
    out["cell_count"] = (out["automorphism_pair_count"] *
                          out["defect_count"] * out["lift_pair_count"])
    return out


def cursor(flat: int, r: dict[str, int]) -> dict[str, int]:
    require(0 <= flat < r["cell_count"], "flat outside cell")
    q, lift = divmod(flat, r["lift_pair_count"])
    aut, defect = divmod(q, r["defect_count"])
    return {"aut_pair_index": aut, "defect_index": defect,
            "lift_pair_index": lift}


def cursor_flat(c: dict[str, Any], r: dict[str, int]) -> int:
    a = integer(c.get("aut_pair_index"), "aut_pair_index")
    d = integer(c.get("defect_index"), "defect_index")
    l = integer(c.get("lift_pair_index"), "lift_pair_index")
    require(a < r["automorphism_pair_count"] and d < r["defect_count"] and
            l < r["lift_pair_count"], "cursor outside cell")
    return (a * r["defect_count"] + d) * r["lift_pair_count"] + l


def plan_digest(plan: dict[str, Any]) -> str:
    body = copy.deepcopy(plan)
    body.pop("plan_sha256", None)
    return digest(body)


def load_manifest() -> dict[str, Any]:
    raw = json.loads(MANIFEST.read_text(encoding="utf-8"))
    require(raw.get("schema") == "d972-dovetail-orchestration/v2" and
            raw.get("campaign_id") == CAMPAIGN and
            raw.get("universe_id") == UNIVERSE and
            raw.get("search_input_set_sha256") == INPUT_DIGEST,
            "frozen v2 manifest drift")
    require(file_digest(MANIFEST) == MANIFEST_SHA and file_digest(WORKER) == WORKER_SHA and
            file_digest(V1_WORKER) == V1_WORKER_SHA and file_digest(COMMON) == COMMON_SHA,
            "frozen v2 source digest drift")
    return raw


def load_cell(path: Path) -> dict[str, Any]:
    cell = json.loads(path.read_text(encoding="utf-8"))
    require(cell.get("schema") == "d972-dovetail-b3-cell/v2", "cell schema drift")
    require(cell.get("campaign_id") == CAMPAIGN and cell.get("universe_id") == UNIVERSE and
            cell.get("input_digest") == INPUT_DIGEST, "cell campaign/input drift")
    run = cell.get("source_run_id")
    require(isinstance(run, str) and run.isdigit() and not run.startswith("0"),
            "source run id malformed")
    state_sha = cell.get("source_state_sha256")
    require(isinstance(state_sha, str) and len(state_sha) == 64 and
            all(c in "0123456789abcdef" for c in state_sha), "source state digest malformed")
    require(integer(cell.get("source_flat"), "source_flat") >= 0, "source_flat missing")
    material_sha = cell.get("source_material_sha256")
    require(isinstance(material_sha, str) and len(material_sha) == 64 and
            all(c in "0123456789abcdef" for c in material_sha),
            "source material digest malformed")
    table = cell.get("kernel_table")
    require(isinstance(table, list) and len(table) == integer(cell.get("k"), "k", 1),
            "kernel table malformed")
    rels = cell.get("q_relators")
    keys = cell.get("target_keys")
    require(isinstance(rels, list) and len(rels) == integer(cell.get("relator_count"), "relator_count", 1) and
            isinstance(keys, list) and len(keys) == 972 and len(set(keys)) == 972 and
            all(isinstance(x, str) for x in keys), "cell finite material missing")
    require(cell.get("table_identity") == digest({"k": cell["k"],
                                                    "h_index": cell["h_index"],
                                                    "table": table}),
            "table identity drift")
    return cell


def load_plan(path: Path, cell: dict[str, Any]) -> dict[str, Any]:
    plan = json.loads(path.read_text(encoding="utf-8"))
    require(plan.get("schema") == PLAN_SCHEMA and plan.get("campaign_id") == CAMPAIGN and
            plan.get("universe_id") == UNIVERSE and plan.get("input_digest") == INPUT_DIGEST,
            "plan schema/campaign drift")
    require(plan.get("manifest_sha256") == MANIFEST_SHA and
            plan.get("worker_sha256") == WORKER_SHA and
            plan.get("cell") == {k: cell[k] for k in ("k", "h_index", "table_identity")},
            "plan frozen binding drift")
    r = plan.get("task_radix")
    expected = radices(cell)
    require(isinstance(r, dict) and all(r.get(k) == v for k, v in expected.items()),
            "plan radix drift")
    require(plan.get("multiplication_convention") ==
            "paper_left_to_right_AbstractProd_GAP_reversed", "paper product convention drift")
    shard = plan.get("shard")
    require(isinstance(shard, dict), "plan shard missing")
    source = integer(cell["source_flat"], "source_flat")
    start = integer(shard.get("flat_start"), "flat_start")
    stop = integer(shard.get("flat_stop"), "flat_stop")
    require(source <= start < stop <= expected["cell_count"], "plan interval invalid")
    require(integer(shard.get("count"), "shard_count", 1) > integer(shard.get("index"), "shard_index"),
            "plan shard index invalid")
    require(plan.get("plan_sha256") == plan_digest(plan), "plan digest drift")
    return plan


def make_plan(cell: dict[str, Any], source_flat: int, count: int, index: int) -> dict[str, Any]:
    r = radices(cell)
    source_flat = integer(source_flat, "source_flat")
    require(source_flat < r["cell_count"], "source_flat exhausts cell")
    local_start, local_stop = balanced(r["cell_count"] - source_flat, count, index)
    plan = {
        "schema": PLAN_SCHEMA, "status": "PRE_REGISTERED_B3_FINITE_SHARD",
        "campaign_id": CAMPAIGN, "universe_id": UNIVERSE, "input_digest": INPUT_DIGEST,
        "manifest_sha256": MANIFEST_SHA, "worker_sha256": WORKER_SHA,
        "multiplication_convention": "paper_left_to_right_AbstractProd_GAP_reversed",
        "cell": {"k": cell["k"], "h_index": cell["h_index"],
                 "table_identity": cell["table_identity"]},
        "task_radix": r,
        "shard": {"index": index, "count": count,
                  "flat_start": source_flat + local_start,
                  "flat_stop": source_flat + local_stop,
                  "coverage_start": source_flat,
                  "interval_semantics": "half_open"},
        "terminal_policy": {"finite_exhaustion": "EXHAUSTED_THIS_FINITE_SHARD",
                             "global_b": False, "candidate": "A_WITNESS_CANDIDATE"},
    }
    plan["plan_sha256"] = plan_digest(plan)
    return plan


def gap_value(x: Any) -> str:
    if isinstance(x, bool): return "true" if x else "false"
    if isinstance(x, int): return str(x)
    if isinstance(x, str): return json.dumps(x, ensure_ascii=True)
    if isinstance(x, list): return "[" + ",".join(gap_value(v) for v in x) + "]"
    if isinstance(x, dict):
        return "rec(" + ",".join(f"{k}:={gap_value(x[k])}" for k in x) + ")"
    raise Stop("unsupported GAP task value")


def task_text(task: dict[str, Any]) -> str:
    keys = ("schema", "campaign_id", "universe_id", "input_digest", "source_run_id",
            "source_state_sha256", "handoff_sha256", "plan_sha256", "manifest_sha256",
            "table_identity", "cursor_sha256", "k", "h_index", "aut_count",
            "aut_pair_index", "defect_index", "lift_pair_index", "candidate_index",
            "shard_index", "shard_count", "flat_index", "flat_start", "flat_stop", "q_order")
    lines = ["D972_TASK := rec("]
    for k in keys: lines.append(f"  {k}:={gap_value(task[k])},")
    for k in ("task_radix", "kernel_table", "q_relators", "target_keys"):
        lines.append(f"  {k}:={gap_value(task[k])},")
    lines += ["  calibration_only:=false,", "  smallgroups_complete:=true", ");;"]
    return "\n".join(lines) + "\n"


def make_task(cell: dict[str, Any], plan: dict[str, Any], flat: int) -> dict[str, Any]:
    r = plan["task_radix"]
    c = cursor(flat, r)
    return {
        "schema": "d972-dovetail-shard-task/v2", "campaign_id": CAMPAIGN,
        "universe_id": UNIVERSE, "input_digest": INPUT_DIGEST,
        "source_run_id": cell["source_run_id"], "source_state_sha256": cell["source_state_sha256"],
        "handoff_sha256": cell["source_material_sha256"],
        "plan_sha256": plan["plan_sha256"], "manifest_sha256": MANIFEST_SHA,
        "table_identity": cell["table_identity"], "cursor_sha256": digest(c),
        "k": cell["k"], "h_index": cell["h_index"], "aut_count": r["automorphism_count"],
        **c, "candidate_index": flat, "shard_index": plan["shard"]["index"],
        "shard_count": plan["shard"]["count"], "flat_index": flat,
        "flat_start": plan["shard"]["flat_start"], "flat_stop": plan["shard"]["flat_stop"],
        "q_order": 8817984, "task_radix": r, "kernel_table": cell["kernel_table"],
        "q_relators": cell["q_relators"], "target_keys": cell["target_keys"],
    }


def run_worker(task: dict[str, Any], task_path: Path, output: Path, mode: str,
               timeout: int) -> tuple[str, dict[str, Any] | None]:
    task_path.write_text(task_text(task), encoding="ascii", newline="\n")
    task_sha = file_digest(task_path)
    env = os.environ.copy()
    env.update({"D972_MODE": mode, "D972_WORKER_MODE": mode,
                "D972_OUT": str(output.resolve()), "D972_WORKER_OUTPUT": str(output.resolve()),
                "D972_TASK_G": str(task_path.resolve()), "D972_TASK_DIGEST": task_sha,
                "D972_UNIVERSE_ID": UNIVERSE, "D972_INPUT_DIGEST": INPUT_DIGEST,
                "D972_DMTCP_ENABLED": "0", "D972_DMTCP_CONTRACT_SHA256": ""})
    output.unlink(missing_ok=True)
    gap = shutil.which("gap")
    if gap is None: return "MALFORMED_RECEIPT", None
    try:
        p = subprocess.run([gap, "-q", "--quitonbreak", str(WORKER)], cwd=ROOT,
                           env=env, text=True, encoding="utf-8", errors="replace",
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                           timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        return "TIMEOUT", None
    if p.returncode != 0 or not output.is_file():
        return "MALFORMED_RECEIPT", None
    try:
        value = json.loads(output.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "MALFORMED_RECEIPT", None
    if not isinstance(value, dict): return "MALFORMED_RECEIPT", None
    if value.get("schema") != "d972_dovetail_worker/v2" or value.get("status") != "PASS" or \
       value.get("mode") != mode or value.get("task_digest") != task_sha:
        return "MALFORMED_RECEIPT", value
    return "PASS", value


def append_row(path: Path, rows: list[dict[str, Any]], row: dict[str, Any]) -> dict[str, Any]:
    row = copy.deepcopy(row)
    row.update({"schema": ROW_SCHEMA, "record_index": len(rows),
                "parent_record_sha256": rows[-1]["record_sha256"] if rows else None,
                "record_sha256": ZERO})
    row["record_sha256"] = digest(row)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8", newline="\n") as stream:
        stream.write(canonical(row).decode() + "\n")
        stream.flush(); os.fsync(stream.fileno())
    rows.append(row)
    return row


def load_rows(path: Path) -> list[dict[str, Any]]:
    if not path.exists(): return []
    rows: list[dict[str, Any]] = []
    parent = None
    for line in path.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        require(row.get("schema") == ROW_SCHEMA and row.get("record_index") == len(rows) and
                row.get("parent_record_sha256") == parent, "ledger sequence drift")
        claimed = row.get("record_sha256"); body = copy.deepcopy(row); body["record_sha256"] = ZERO
        require(claimed == digest(body), "ledger digest drift")
        rows.append(row); parent = claimed
    return rows


def state_hash(state: dict[str, Any]) -> str:
    body = copy.deepcopy(state); body["state_sha256"] = ZERO
    return digest(body)


def run(args: argparse.Namespace) -> int:
    manifest = load_manifest(); bundle = args.bundle.resolve(); cell = load_cell(bundle / "cell.json")
    plan = load_plan(bundle / "plan.json", cell)
    out = args.out_dir.resolve(); out.mkdir(parents=True, exist_ok=True)
    ledger_path = out / "ledger.jsonl"; state_path = out / "state.json"
    rows = load_rows(ledger_path)
    if state_path.exists():
        state = json.loads(state_path.read_text(encoding="utf-8"))
        require(state.get("schema") == STATE_SCHEMA and state.get("plan_sha256") == plan["plan_sha256"] and
                state.get("state_sha256") == state_hash(state), "state drift")
        next_flat = integer(state.get("next_flat"), "next_flat")
        require(plan["shard"]["flat_start"] <= next_flat <= plan["shard"]["flat_stop"], "state cursor drift")
        require(len(rows) == next_flat - plan["shard"]["flat_start"], "state/ledger count drift")
    else:
        next_flat = plan["shard"]["flat_start"]
        state = {"schema": STATE_SCHEMA, "campaign_id": CAMPAIGN,
                 "plan_sha256": plan["plan_sha256"], "next_flat": next_flat,
                 "status": "RUNNING", "state_sha256": ZERO}
        state["state_sha256"] = state_hash(state); atomic(state_path, state)
    classification = "INCOMPLETE_RECEIPT"
    while next_flat < plan["shard"]["flat_stop"]:
        flat = next_flat; task = make_task(cell, plan, flat)
        task_path = out / "tasks" / f"task_{flat:08d}.g"; candidate_path = out / "workers" / f"candidate_{flat:08d}.json"
        status, candidate = run_worker(task, task_path, candidate_path, "candidate", args.cell_timeout)
        if status != "PASS" or candidate is None:
            classification = status; break
        payload = candidate.get("payload", {})
        accepted = candidate.get("accepted_count")
        if accepted not in (0, 1):
            classification = "MALFORMED_RECEIPT"; break
        if accepted == 1:
            if candidate.get("classification_complete") is not False or \
               candidate.get("outer_advance_authorized") is not False:
                classification = "MALFORMED_RECEIPT"; break
        elif candidate.get("classification_complete") is not True or \
             candidate.get("outer_advance_authorized") is not True:
            classification = "MALFORMED_RECEIPT"; break
        zero = False; isolated = False; exact = False; target_count = None; shadow_path = None
        if accepted == 1:
            shadow_path = out / "workers" / f"shadow_{flat:08d}.json"
            status, shadow = run_worker(task, task_path, shadow_path, "shadow-fiber", args.cell_timeout)
            if status != "PASS" or shadow is None:
                classification = status; break
            sp = shadow.get("payload", {})
            if shadow.get("classification_complete") is not True or \
               shadow.get("outer_advance_authorized") is not True:
                classification = "INCOMPLETE_RECEIPT"; break
            zero = sp.get("campaign_stop_first_empty_fiber") is True
            isolated = sp.get("isolated") is True
            exact = sp.get("exact_972_fibers") is True
            target_count = sp.get("target_key_count")
            if not isinstance(target_count, int): classification = "MALFORMED_RECEIPT"; break
            if shadow.get("classification_complete") is not True:
                classification = "INCOMPLETE_RECEIPT"; break
        row_status = "A_WITNESS_CANDIDATE" if zero and isolated and exact and target_count == 972 else "COMPLETE_NO_A"
        append_row(ledger_path, rows, {"flat_index": flat, "task_sha256": file_digest(task_path),
            "candidate_sha256": file_digest(candidate_path), "shadow_sha256": file_digest(shadow_path) if shadow_path else None,
            "status": row_status, "complete": True, "zero_fiber": zero,
            "isolated": isolated, "exact_972_fibers": exact, "target_key_count": target_count})
        next_flat += 1
        state.update(next_flat=next_flat, status="RUNNING", state_sha256=ZERO)
        state["state_sha256"] = state_hash(state); atomic(state_path, state)
        if row_status == "A_WITNESS_CANDIDATE": classification = row_status; break
    if classification == "INCOMPLETE_RECEIPT" and next_flat == plan["shard"]["flat_stop"]:
        classification = "EXHAUSTED_THIS_FINITE_SHARD"
    if next_flat == plan["shard"]["flat_stop"] and classification == "INCOMPLETE_RECEIPT":
        classification = "EXHAUSTED_THIS_FINITE_SHARD"
    receipt = {"schema": RECEIPT_SCHEMA, "status": classification, "campaign_id": CAMPAIGN,
               "universe_id": UNIVERSE, "input_digest": INPUT_DIGEST,
               "manifest_sha256": MANIFEST_SHA, "worker_sha256": WORKER_SHA,
               "plan_sha256": plan["plan_sha256"], "next_flat": next_flat,
               "flat_start": plan["shard"]["flat_start"], "flat_stop": plan["shard"]["flat_stop"],
               "ledger_sha256": file_digest(ledger_path) if ledger_path.exists() else None,
               "global_b_status": "UNKNOWN_NOT_GLOBAL_B"}
    atomic(out / "adapter-receipt.json", receipt)
    return 0 if classification in {"A_WITNESS_CANDIDATE", "EXHAUSTED_THIS_FINITE_SHARD"} else 2


def self_test() -> None:
    r = {"k": 3, "relator_count": 2, "aut_count": 5}; rr = radices(r)
    spans = [balanced(rr["cell_count"], 7, i) for i in range(7)]
    require(spans[0][0] == 0 and spans[-1][1] == rr["cell_count"], "coverage endpoints")
    require(all(a[1] == b[0] for a, b in zip(spans, spans[1:])), "gap/overlap")
    for x in (0, rr["cell_count"] - 1): require(cursor_flat(cursor(x, rr), rr) == x, "cursor roundtrip")
    print("B3_SHARD_ADAPTER_SELFTEST_PASS ledger=half_open_nonoverlap status=finite_unknown")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--make-plan", action="store_true")
    parser.add_argument("--cell-json", type=Path)
    parser.add_argument("--source-flat", type=int)
    parser.add_argument("--shard-count", type=int)
    parser.add_argument("--shard-index", type=int)
    parser.add_argument("--plan-output", type=Path)
    parser.add_argument("--bundle", type=Path, default=ROOT / "search/certs/d972_dovetail_b3_shard_bundle_v2")
    parser.add_argument("--out-dir", type=Path, default=ROOT / "ci/out/d972_dovetail_b3_shard_v2")
    parser.add_argument("--cell-timeout", type=int, default=900)
    args = parser.parse_args()
    require(sum(bool(x) for x in (args.self_test, args.run, args.make_plan)) == 1,
            "choose exactly one mode")
    if args.self_test: self_test(); return 0
    if args.make_plan:
        require(args.cell_json and args.source_flat is not None and args.shard_count and
                args.shard_index is not None and args.plan_output,
                "make-plan arguments missing")
        load_manifest(); cell = load_cell(args.cell_json.resolve())
        plan = make_plan(cell, args.source_flat, args.shard_count, args.shard_index)
        atomic(args.plan_output.resolve(), plan)
        print(json.dumps({"status": plan["status"], "plan_sha256": plan["plan_sha256"]}, sort_keys=True))
        return 0
    try: return run(args)
    except (Stop, OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"B3_SHARD_ADAPTER_STOP {exc}", file=sys.stderr); return 2


if __name__ == "__main__":
    raise SystemExit(main())
