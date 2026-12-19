#!/usr/bin/env python3
"""Fail-closed B3 shard adapter v3.

This is a small v3 boundary around the frozen v2 GAP worker.  It deliberately
does not claim that a worker status bit is a mathematical certificate.  The
full candidate and shadow envelopes are copied into every ledger row; the
independent v3 checker consequently revalidates the payload and the artifact
bytes instead of trusting a row of derived booleans.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
V2 = ROOT / "search/d972_dovetail_b3_shard_adapter_v2.py"
V2_WORKER = ROOT / "search/d972_dovetail_worker_v2.g"
CAMPAIGN = "d972-roof-A-semidecision-v2"
UNIVERSE = "B3-stable-marked-extensions-over-K9-intersection-NS4-k-ge-3/v2"
INPUT = "48d2d91ef56f2cc73a75b559aed378f48d5d28d1e04a964ccfd6fb5502713969"
MANIFEST_SHA = "c6ee557fab7a63f05759aa24451fe4726ae822cb67ffdf783ab77473b6533ace"
WORKER_SHA = "1760a78c82aeb63c4a67df608a91d3deff3c99aaeb3ed66aba38ac32a5f26972"
PLAN_SCHEMA = "d972-dovetail-b3-shard-plan/v3"
STATE_SCHEMA = "d972-dovetail-b3-shard-state/v3"
ROW_SCHEMA = "d972-dovetail-b3-shard-row/v3"
RECEIPT_SCHEMA = "d972-dovetail-b3-shard-receipt/v3"
ZERO = "0" * 64


class Stop(RuntimeError):
    pass


def req(ok: bool, msg: str) -> None:
    if not ok:
        raise Stop(msg)


def can(x: Any) -> bytes:
    return json.dumps(x, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")


def sha(x: Any) -> str:
    return hashlib.sha256(can(x)).hexdigest()


def target_digest(keys: list[str]) -> str:
    return hashlib.sha256(("\n".join(sorted(keys)) + "\n").encode("utf-8")).hexdigest()


def fd(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def atomic(p: Path, x: Any) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    h, n = tempfile.mkstemp(prefix=p.name + ".", dir=str(p.parent))
    try:
        with os.fdopen(h, "w", encoding="utf-8", newline="\n") as f:
            json.dump(x, f, ensure_ascii=True, sort_keys=True, indent=2)
            f.write("\n"); f.flush(); os.fsync(f.fileno())
        os.replace(n, p)
    finally:
        try: os.unlink(n)
        except FileNotFoundError: pass


def legacy() -> Any:
    spec = importlib.util.spec_from_file_location("b3_adapter_v2_frozen", V2)
    req(spec is not None and spec.loader is not None, "cannot load frozen v2 helpers")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


L = legacy()


def load_cell(p: Path) -> dict[str, Any]:
    """Require the checkpoint handoff contract, not merely a v2 cell dump."""
    x = json.loads(p.read_text(encoding="utf-8"))
    req(x.get("schema") == "d972-dovetail-b3-cell/v3", "UNTRUSTED_CELL_HANDOFF:schema")
    req(x.get("campaign_id") == CAMPAIGN and x.get("universe_id") == UNIVERSE and
        x.get("input_digest") == INPUT, "cell campaign/input drift")
    src = x.get("source"); req(isinstance(src, dict), "UNTRUSTED_CELL_HANDOFF:source")
    req(src.get("extraction_status") ==
        "CHECKPOINT_RESTART_AND_SOURCE_REPLAY_PASS", "UNTRUSTED_CELL_HANDOFF:extraction")
    for k in ("run_id", "commit_sha", "workflow", "checkpoint_manifest_sha256",
              "extraction_tool_sha256"):
        req(isinstance(src.get(k), str) and src[k], "UNTRUSTED_CELL_HANDOFF:" + k)
    req(isinstance(src.get("images"), list) and src["images"],
        "UNTRUSTED_CELL_HANDOFF:images")
    for im in src["images"]:
        req(isinstance(im, dict) and isinstance(im.get("path"), str) and
            isinstance(im.get("sha256"), str) and len(im["sha256"]) == 64 and
            isinstance(im.get("size"), int) and im["size"] >= 0,
            "UNTRUSTED_CELL_HANDOFF:image manifest")
    req(isinstance(x.get("source_state_sha256"), str) and
        len(x["source_state_sha256"]) == 64 and
        isinstance(x.get("source_material_sha256"), str) and
        len(x["source_material_sha256"]) == 64, "cell source digest")
    req(isinstance(x.get("handoff_sha256"), str) and len(x["handoff_sha256"]) == 64,
        "UNTRUSTED_CELL_HANDOFF:handoff digest")
    req(isinstance(x.get("checkpoint_cursor"), int) and
        x["checkpoint_cursor"] == x.get("source_flat"),
        "UNTRUSTED_CELL_HANDOFF:checkpoint cursor")
    req(isinstance(x.get("logical_outer_cursor"), int) and
        x["logical_outer_cursor"] == x.get("source_flat"),
        "UNTRUSTED_CELL_HANDOFF:logical cursor")
    # The frozen finite material checks remain useful, but are not a substitute
    # for the provenance checks above.
    req(isinstance(x.get("target_keys"), list) and len(x["target_keys"]) == 972 and
        len(set(x["target_keys"])) == 972 and all(isinstance(k, str) for k in x["target_keys"]),
        "cell target material")
    req(isinstance(x.get("kernel_table"), list) and isinstance(x.get("q_relators"), list),
        "cell source material")
    req(x.get("table_identity") == sha({"k": x.get("k"), "h_index": x.get("h_index"),
                                         "table": x["kernel_table"]}), "table identity drift")
    return x


def plan_digest(x: dict[str, Any]) -> str:
    y = copy.deepcopy(x); y.pop("plan_sha256", None); return sha(y)


def make_plan(cell: dict[str, Any], source: int, count: int, index: int) -> dict[str, Any]:
    r = L.radices(cell); req(isinstance(source, int) and 0 <= source < r["cell_count"], "source_flat")
    start, stop = L.balanced(r["cell_count"] - source, count, index)
    start += source; stop += source
    x = {"schema": PLAN_SCHEMA, "status": "PRE_REGISTERED_B3_FINITE_SHARD_V3",
         "campaign_id": CAMPAIGN, "universe_id": UNIVERSE, "input_digest": INPUT,
         "manifest_sha256": MANIFEST_SHA, "worker_sha256": WORKER_SHA,
         "multiplication_convention": "paper_left_to_right_AbstractProd_GAP_reversed",
         "cell": {"k": cell["k"], "h_index": cell["h_index"],
                  "table_identity": cell["table_identity"],
                  "source_material_sha256": cell["source_material_sha256"]},
         "task_radix": r,
         "coverage": {"coverage_start": source, "cell_count": r["cell_count"],
                      "interval_semantics": "half_open"},
         "shard": {"index": index, "count": count, "flat_start": start,
                   "flat_stop": stop, "coverage_start": source,
                   "interval_semantics": "half_open"},
         "terminal_policy": {"finite_exhaustion": "EXHAUSTED_THIS_FINITE_SUFFIX",
                              "global_b": False, "candidate": "A_WITNESS_CANDIDATE"}}
    x["plan_sha256"] = plan_digest(x); return x


def task(cell: dict[str, Any], plan: dict[str, Any], flat: int) -> dict[str, Any]:
    r = plan["task_radix"]; c = L.cursor(flat, r)
    return {"schema": "d972-dovetail-shard-task/v3", "campaign_id": CAMPAIGN,
            "universe_id": UNIVERSE, "input_digest": INPUT,
            "source_run_id": cell["source"]["run_id"],
            "source_state_sha256": cell["source_state_sha256"],
            "handoff_sha256": cell["handoff_sha256"],
            "plan_sha256": plan["plan_sha256"], "manifest_sha256": MANIFEST_SHA,
            "table_identity": cell["table_identity"], "cursor_sha256": sha(c),
            "k": cell["k"], "h_index": cell["h_index"],
            "aut_count": r["automorphism_count"], **c,
            "candidate_index": flat, "shard_index": plan["shard"]["index"],
            "shard_count": plan["shard"]["count"], "flat_index": flat,
            "flat_start": plan["shard"]["flat_start"],
            "flat_stop": plan["shard"]["flat_stop"], "q_order": 8817984,
            "task_radix": r, "kernel_table": cell["kernel_table"],
            "q_relators": cell["q_relators"], "target_keys": cell["target_keys"]}


def run_worker(t: dict[str, Any], tp: Path, out: Path, mode: str, timeout: int) -> tuple[str, dict[str, Any] | None]:
    tp.parent.mkdir(parents=True, exist_ok=True); tp.write_text(L.task_text(t), encoding="ascii", newline="\n")
    th = fd(tp); out.unlink(missing_ok=True); env = os.environ.copy()
    env.update({"D972_MODE": mode, "D972_WORKER_MODE": mode,
                "D972_OUT": str(out.resolve()), "D972_WORKER_OUTPUT": str(out.resolve()),
                "D972_TASK_G": str(tp.resolve()), "D972_TASK_DIGEST": th,
                "D972_UNIVERSE_ID": UNIVERSE, "D972_INPUT_DIGEST": INPUT,
                "D972_DMTCP_ENABLED": "0", "D972_DMTCP_CONTRACT_SHA256": ""})
    if os.name == "nt":
        cmd = ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
               str(ROOT / "gap.ps1"), str(V2_WORKER)]
        invocation = "repository-gap.ps1"
    else:
        exe = shutil.which("gap"); req(exe is not None, "GAP executable missing")
        cmd = [exe, "-q", "--quitonbreak", str(V2_WORKER)]; invocation = "direct-gap"
    try:
        p = subprocess.run(cmd, cwd=ROOT, env=env, text=True, encoding="utf-8",
                           errors="replace", stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                           timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        return "TIMEOUT", None
    if p.returncode != 0 or not out.is_file(): return "MALFORMED_RECEIPT", None
    try: value = json.loads(out.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError): return "MALFORMED_RECEIPT", None
    if not isinstance(value, dict): return "MALFORMED_RECEIPT", None
    if (value.get("schema") != "d972_dovetail_worker/v2" or value.get("status") != "PASS" or
        value.get("mode") != mode or value.get("task_digest") != th): return "MALFORMED_RECEIPT", value
    req(value.get("universe_id") in (None, UNIVERSE), "receipt universe drift")
    req(value.get("input_digest") in (None, INPUT), "receipt input drift")
    payload = value.get("payload"); req(isinstance(payload, dict), "receipt payload missing")
    # The v2 worker's payload_sha256 is over GAP's pre-JSON text.  It is retained
    # as a claim, but never treated as a re-computable proof after JSON parsing.
    req(isinstance(value.get("payload_sha256"), str) and len(value["payload_sha256"]) == 64,
        "receipt payload digest claim")
    cur = value.get("outer_cursor_before", value.get("cursor_before"))
    req(cur == {k: t[k] for k in ("aut_pair_index", "defect_index", "lift_pair_index")},
        "receipt cursor/task mismatch")
    rr = value.get("radices")
    req(isinstance(rr, dict), "receipt radices missing")
    # GAP emits the finite worker radix names; compare every emitted value to
    # the task binding.  Extra diagnostic fields are allowed, missing fields are
    # not.  This closes the v2 gap where a forged status could hide a different
    # finite cell.
    radix_map = {"automorphism_count": t["task_radix"]["automorphism_count"],
                 "automorphism_pair_count": t["task_radix"]["automorphism_pair_count"],
                 "defect_count": t["task_radix"]["defect_count"],
                 "extension_class_count": t["task_radix"]["automorphism_pair_count"] * t["task_radix"]["defect_count"],
                 "marked_orbit_count": t["task_radix"]["lift_pair_count"]}
    for k, expected in radix_map.items(): req(rr.get(k) == expected, "receipt radix mismatch:" + k)
    value["v3_invocation"] = invocation
    return "PASS", value


def candidate_ok(e: dict[str, Any]) -> bool:
    p = e.get("payload", {}); a = e.get("accepted_count", p.get("accepted_count") if isinstance(p, dict) else None)
    if a not in (0, 1) or not isinstance(p, dict): return False
    if e.get("classification_complete") is not (a == 0): return False
    if e.get("outer_advance_authorized") is not (a == 0): return False
    if p.get("accepted_count") != a: return False
    return True


def shadow_ok(e: dict[str, Any], keys: list[str]) -> bool:
    p = e.get("payload", {})
    if not isinstance(p, dict) or e.get("classification_complete") is not True or \
       e.get("outer_advance_authorized") is not True: return False
    if p.get("target_count") not in (None, 972) or p.get("target_key_count") != 972: return False
    if p.get("target_key_order_sha256") not in (None, target_digest(keys)): return False
    if not isinstance(p.get("exact_972_fibers"), bool) or not isinstance(p.get("isolated"), bool): return False
    z = p.get("zero_keys", []); zi = p.get("zero_indices", []); zc = p.get("zero_count")
    return isinstance(z, list) and isinstance(zi, list) and isinstance(zc, int) and \
        zc == len(z) == len(zi) and all(k in keys for k in z)


def record(path: Path, rows: list[dict[str, Any]], x: dict[str, Any]) -> None:
    x = copy.deepcopy(x); x.update({"schema": ROW_SCHEMA, "record_index": len(rows),
        "parent_record_sha256": rows[-1]["record_sha256"] if rows else None,
        "record_sha256": ZERO}); x["record_sha256"] = sha(x)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8", newline="\n") as f: f.write(can(x).decode() + "\n")
    rows.append(x)


def state_sha(x: dict[str, Any]) -> str:
    y = copy.deepcopy(x); y["state_sha256"] = ZERO; return sha(y)


def run(a: argparse.Namespace) -> int:
    L.load_manifest(); bundle = a.bundle.resolve(); cell = load_cell(bundle / "cell.json")
    plan = json.loads((bundle / "plan.json").read_text(encoding="utf-8")); req(plan.get("schema") == PLAN_SCHEMA and plan.get("campaign_id") == CAMPAIGN and plan.get("universe_id") == UNIVERSE and plan.get("input_digest") == INPUT, "v3 plan binding")
    req(plan.get("manifest_sha256") == MANIFEST_SHA and plan.get("worker_sha256") == WORKER_SHA and
        plan.get("cell") == {"k": cell["k"], "h_index": cell["h_index"], "table_identity": cell["table_identity"], "source_material_sha256": cell["source_material_sha256"]}, "v3 plan cell binding")
    req(plan.get("plan_sha256") == plan_digest(plan), "plan digest drift")
    out = a.out_dir.resolve(); out.mkdir(parents=True, exist_ok=True); ledger = out / "ledger.jsonl"
    statep = out / "state.json"; rows: list[dict[str, Any]] = []
    if ledger.exists():
        for line in ledger.read_text(encoding="utf-8").splitlines(): rows.append(json.loads(line))
    if statep.exists():
        st = json.loads(statep.read_text(encoding="utf-8")); req(st.get("state_sha256") == state_sha(st), "state drift"); nxt = st["next_flat"]
    else:
        nxt = plan["shard"]["flat_start"]; st = {"schema": STATE_SCHEMA, "plan_sha256": plan["plan_sha256"], "next_flat": nxt, "status": "RUNNING", "state_sha256": ZERO}; st["state_sha256"] = state_sha(st); atomic(statep, st)
    classification = "INCOMPLETE_RECEIPT"
    while nxt < plan["shard"]["flat_stop"]:
        t = task(cell, plan, nxt); tp = out / "tasks" / (f"task_{nxt:08d}.g"); cp = out / "workers" / (f"candidate_{nxt:08d}.json")
        status, ce = run_worker(t, tp, cp, "candidate", a.cell_timeout)
        if status != "PASS" or ce is None or not candidate_ok(ce): classification = status if status != "PASS" else "MALFORMED_RECEIPT"; break
        se = None; sp = None
        accepted = ce.get("accepted_count", ce["payload"].get("accepted_count"))
        if accepted == 1:
            sp = out / "workers" / (f"shadow_{nxt:08d}.json"); status, se = run_worker(t, tp, sp, "shadow-fiber", a.cell_timeout)
            if status != "PASS" or se is None or not shadow_ok(se, cell["target_keys"]): classification = status if status != "PASS" else "MALFORMED_RECEIPT"; break
        zero = bool(se and se["payload"].get("campaign_stop_first_empty_fiber") is True)
        iso = bool(se and se["payload"].get("isolated") is True)
        exact = bool(se and se["payload"].get("exact_972_fibers") is True)
        target = se["payload"].get("target_key_count") if se else None
        rs = "A_WITNESS_CANDIDATE" if zero and iso and exact and target == 972 else "COMPLETE_NO_A"
        record(ledger, rows, {"plan_sha256": plan["plan_sha256"], "flat_index": nxt,
          "task_path": str(tp.relative_to(out)), "task_sha256": fd(tp), "candidate_path": str(cp.relative_to(out)),
          "shadow_path": str(sp.relative_to(out)) if sp else None,
          "candidate_sha256": fd(cp), "shadow_sha256": fd(sp) if sp else None,
          "candidate_envelope": ce, "shadow_envelope": se, "status": rs,
          "complete": True, "zero_fiber": zero, "isolated": iso,
          "exact_972_fibers": exact, "target_key_count": target})
        nxt += 1; st.update(next_flat=nxt, state_sha256=ZERO); st["state_sha256"] = state_sha(st); atomic(statep, st)
        if rs == "A_WITNESS_CANDIDATE": classification = rs; break
    if nxt == plan["shard"]["flat_stop"] and classification == "INCOMPLETE_RECEIPT": classification = "EXHAUSTED_THIS_FINITE_SUFFIX"
    receipt = {"schema": RECEIPT_SCHEMA, "status": classification,
      "campaign_id": CAMPAIGN, "universe_id": UNIVERSE, "input_digest": INPUT,
      "plan_sha256": plan["plan_sha256"], "next_flat": nxt,
      "flat_start": plan["shard"]["flat_start"], "flat_stop": plan["shard"]["flat_stop"],
      "coverage_start": plan["coverage"]["coverage_start"], "ledger_sha256": fd(ledger) if ledger.exists() else None,
      "global_b_status": "UNKNOWN_NOT_GLOBAL_B"}
    atomic(out / "adapter-receipt.json", receipt)
    artifact = a.artifact_root.resolve()
    try: out.relative_to(artifact)
    except ValueError: raise Stop("output is outside artifact root")
    atomic(artifact / "d972_b3_shard_artifact_manifest_v3.json", {
      "schema": "d972-dovetail-b3-artifact-manifest/v3", "status": classification,
      "bundle": str(bundle), "output": str(out), "receipt": str(out / "adapter-receipt.json"),
      "ledger": str(ledger), "state": str(statep), "artifact_root": str(artifact),
      "global_b_status": "UNKNOWN_NOT_GLOBAL_B"})
    return 0 if classification in {"A_WITNESS_CANDIDATE", "EXHAUSTED_THIS_FINITE_SUFFIX"} else 2


def self_test() -> None:
    assert candidate_ok({"accepted_count": 0, "classification_complete": True,
                         "outer_advance_authorized": True, "payload": {"accepted_count": 0}})
    assert not candidate_ok({"accepted_count": 0, "classification_complete": True,
                             "outer_advance_authorized": True, "payload": {"accepted_count": 1}})
    print("B3_SHARD_ADAPTER_V3_SELFTEST_PASS payload_replay=required suffix=typed")


def main() -> int:
    ap = argparse.ArgumentParser(); ap.add_argument("--self-test", action="store_true"); ap.add_argument("--run", action="store_true")
    ap.add_argument("--bundle", type=Path, default=ROOT / "search/certs/d972_dovetail_b3_shard_bundle_v3"); ap.add_argument("--out-dir", type=Path, default=ROOT / "ci/out/d972_dovetail_b3_shard_v3"); ap.add_argument("--artifact-root", type=Path, default=ROOT / "ci/out"); ap.add_argument("--cell-timeout", type=int, default=900)
    a = ap.parse_args()
    try:
        req(a.self_test ^ a.run, "choose exactly one mode"); return self_test() or 0 if a.self_test else run(a)
    except (Stop, OSError, ValueError, json.JSONDecodeError) as e:
        print("B3_SHARD_ADAPTER_V3_STOP " + str(e), file=sys.stderr); return 2


if __name__ == "__main__": raise SystemExit(main())
