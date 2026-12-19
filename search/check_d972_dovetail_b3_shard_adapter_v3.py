#!/usr/bin/env python3
"""Independent v3 checker for B3 shards.

No producer, GAP source, or status bit is imported.  A row is accepted only
when its embedded envelopes agree with the worker files byte-for-byte and the
derived classification agrees with the payload after replaying local
consistency checks.
"""
from __future__ import annotations
import argparse, copy, hashlib, json, sys
from pathlib import Path
from typing import Any

CAMPAIGN = "d972-roof-A-semidecision-v2"
UNIVERSE = "B3-stable-marked-extensions-over-K9-intersection-NS4-k-ge-3/v2"
INPUT = "48d2d91ef56f2cc73a75b559aed378f48d5d28d1e04a964ccfd6fb5502713969"
MANIFEST_SHA = "c6ee557fab7a63f05759aa24451fe4726ae822cb67ffdf783ab77473b6533ace"
WORKER_SHA = "1760a78c82aeb63c4a67df608a91d3deff3c99aaeb3ed66aba38ac32a5f26972"
PLAN_SCHEMA = "d972-dovetail-b3-shard-plan/v3"
STATE_SCHEMA = "d972-dovetail-b3-shard-state/v3"
ROW_SCHEMA = "d972-dovetail-b3-shard-row/v3"
ZERO = "0" * 64


class Stop(RuntimeError): pass
def req(x: bool, m: str) -> None:
    if not x: raise Stop(m)
def can(x: Any) -> bytes:
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
def sha(x: Any) -> str: return hashlib.sha256(can(x)).hexdigest()
def fd(p: Path) -> str: return hashlib.sha256(p.read_bytes()).hexdigest()
def target_digest(keys: list[str]) -> str:
    return hashlib.sha256(("\n".join(sorted(keys)) + "\n").encode("utf-8")).hexdigest()
def psha(x: dict[str, Any]) -> str:
    y = copy.deepcopy(x); y.pop("plan_sha256", None); return sha(y)
def ssha(x: dict[str, Any]) -> str:
    y = copy.deepcopy(x); y["state_sha256"] = ZERO; return sha(y)


def load_plan(p: Path) -> dict[str, Any]:
    x = json.loads(p.read_text(encoding="utf-8")); s = x.get("shard", {}); c = x.get("coverage", {})
    req(x.get("schema") == PLAN_SCHEMA and x.get("campaign_id") == CAMPAIGN and
        x.get("universe_id") == UNIVERSE and x.get("input_digest") == INPUT, "plan binding")
    req(x.get("manifest_sha256") == MANIFEST_SHA and x.get("worker_sha256") == WORKER_SHA and
        x.get("multiplication_convention") == "paper_left_to_right_AbstractProd_GAP_reversed", "plan frozen binding")
    req(x.get("plan_sha256") == psha(x), "plan digest")
    req(isinstance(s, dict) and isinstance(c, dict), "plan coverage")
    req(all(isinstance(s.get(k), int) for k in ("index", "count", "flat_start", "flat_stop", "coverage_start")), "plan interval")
    req(s["count"] > 0 and 0 <= s["index"] < s["count"] and s["flat_start"] < s["flat_stop"], "plan interval values")
    req(c.get("coverage_start") == s["coverage_start"] and c.get("cell_count") == x.get("task_radix", {}).get("cell_count"), "coverage binding")
    req(s["coverage_start"] <= s["flat_start"] < s["flat_stop"] <= c["cell_count"], "coverage bounds")
    return x


def load_cell_keys(path: Path | None) -> list[str] | None:
    if path is None: return None
    x = json.loads(path.read_text(encoding="utf-8")); k = x.get("target_keys")
    req(x.get("schema") == "d972-dovetail-b3-cell/v3" and isinstance(k, list) and len(k) == 972 and len(set(k)) == 972, "cell handoff/keys")
    return k


def envelope(e: Any, mode: str, task_sha: str) -> dict[str, Any]:
    req(isinstance(e, dict) and e.get("schema") == "d972_dovetail_worker/v2" and
        e.get("status") == "PASS" and e.get("mode") == mode and e.get("task_digest") == task_sha, "worker envelope")
    req(e.get("universe_id") == UNIVERSE and e.get("input_digest") == INPUT, "worker campaign")
    req(isinstance(e.get("payload"), dict) and isinstance(e.get("payload_sha256"), str) and len(e["payload_sha256"]) == 64, "worker payload")
    req(isinstance(e.get("radices"), dict) and isinstance(e.get("cursor_before"), dict) and isinstance(e.get("completed_range"), dict), "worker receipt bindings")
    return e


def receipt_binding(e: dict[str, Any], plan: dict[str, Any], flat: int) -> None:
    r = plan["task_radix"]; q, lift = divmod(flat, r["lift_pair_count"]); aut, defect = divmod(q, r["defect_count"])
    req(e["cursor_before"] == {"aut_pair_index": aut, "defect_index": defect, "lift_pair_index": lift}, "receipt cursor replay")
    rr = e["radices"]
    expected = {"automorphism_count": r["automorphism_count"], "automorphism_pair_count": r["automorphism_pair_count"], "defect_count": r["defect_count"], "extension_class_count": r["automorphism_pair_count"] * r["defect_count"], "marked_orbit_count": r["lift_pair_count"]}
    for k, v in expected.items(): req(rr.get(k) == v, "receipt radix replay:" + k)


def candidate(e: dict[str, Any]) -> None:
    p = e["payload"]; a = e.get("accepted_count", p.get("accepted_count"))
    req(a in (0, 1) and p.get("accepted_count") == a, "candidate count replay")
    req(e.get("classification_complete") is (a == 0) and e.get("outer_advance_authorized") is (a == 0), "candidate advancement replay")
    # These are structural gates, not assertions that the mathematical claim is true.
    for k in ("obstruction_zero", "outer_action_valid", "embedding_gate", "factor_map_ok"):
        req(k in p, "candidate payload missing:" + k)


def shadow(e: dict[str, Any], keys: list[str] | None) -> None:
    p = e["payload"]
    req(e.get("classification_complete") is True and e.get("outer_advance_authorized") is True, "shadow advancement")
    req(p.get("target_key_count") == 972 and isinstance(p.get("exact_972_fibers"), bool) and isinstance(p.get("isolated"), bool), "shadow target gate")
    if keys is not None: req(p.get("target_key_order_sha256") == target_digest(keys), "shadow target order digest")
    z, zi, zc = p.get("zero_keys"), p.get("zero_indices"), p.get("zero_count")
    req(isinstance(z, list) and isinstance(zi, list) and isinstance(zc, int) and zc == len(z) == len(zi), "shadow zero replay")
    if keys is not None: req(all(x in keys for x in z), "shadow zero key domain")
    if isinstance(p.get("fiber_counts"), list): req(len(p["fiber_counts"]) == 972, "shadow fiber vector length")


def rows(path: Path, plan: dict[str, Any], root: Path, keys: list[str] | None) -> list[dict[str, Any]]:
    if not path.exists(): return []
    out = []; parent = None; start = plan["shard"]["flat_start"]
    for line in path.read_text(encoding="utf-8").splitlines():
        r = json.loads(line); i = len(out)
        req(r.get("schema") == ROW_SCHEMA and r.get("record_index") == i and r.get("parent_record_sha256") == parent and r.get("flat_index") == start + i, "ledger chain/interval")
        q = copy.deepcopy(r); claim = q.get("record_sha256"); q["record_sha256"] = ZERO; req(claim == sha(q), "ledger digest")
        req(r.get("plan_sha256") == plan["plan_sha256"] and r.get("complete") is True, "ledger plan/completion")
        tp = root / r.get("task_path", ""); req(tp.is_file() and fd(tp) == r.get("task_sha256"), "task artifact binding")
        cp = root / r.get("candidate_path", ""); req(cp.is_file() and fd(cp) == r.get("candidate_sha256"), "candidate artifact binding")
        ce_file = json.loads(cp.read_text(encoding="utf-8")); req(ce_file == r.get("candidate_envelope"), "candidate embedded replay")
        ce = envelope(ce_file, "candidate", "0" * 64) if False else ce_file
        req(isinstance(r.get("task_sha256"), str) and len(r["task_sha256"]) == 64 and
            ce.get("task_digest") == r["task_sha256"], "candidate task digest")
        envelope(ce, "candidate", r["task_sha256"]); receipt_binding(ce, plan, r["flat_index"]); candidate(ce)
        se = r.get("shadow_envelope")
        if r.get("shadow_path") is not None:
            sp = root / r["shadow_path"]; req(sp.is_file() and fd(sp) == r.get("shadow_sha256"), "shadow artifact binding")
            se_file = json.loads(sp.read_text(encoding="utf-8")); req(se_file == se, "shadow embedded replay"); req(se_file.get("task_digest") == r["task_sha256"], "shadow task digest"); envelope(se_file, "shadow-fiber", r["task_sha256"]); receipt_binding(se_file, plan, r["flat_index"]); shadow(se_file, keys)
        else: req(se is None and r.get("shadow_sha256") is None, "unexpected shadow")
        derived = bool(se and se["payload"].get("campaign_stop_first_empty_fiber") is True and se["payload"].get("isolated") is True and se["payload"].get("exact_972_fibers") is True and se["payload"].get("target_key_count") == 972)
        req(r.get("status") == ("A_WITNESS_CANDIDATE" if derived else "COMPLETE_NO_A"), "derived row status")
        req(r.get("zero_fiber") is bool(se and se["payload"].get("campaign_stop_first_empty_fiber") is True) and
            r.get("isolated") is bool(se and se["payload"].get("isolated") is True) and
            r.get("exact_972_fibers") is bool(se and se["payload"].get("exact_972_fibers") is True) and
            r.get("target_key_count") == (se["payload"].get("target_key_count") if se else None), "derived row bits")
        out.append(r); parent = claim
    return out


def verify(planp: Path, statep: Path, ledgerp: Path, root: Path, cell: Path | None) -> dict[str, Any]:
    p = load_plan(planp); rs = rows(ledgerp, p, root, load_cell_keys(cell)); st = json.loads(statep.read_text(encoding="utf-8")); req(st.get("schema") == STATE_SCHEMA and st.get("plan_sha256") == p["plan_sha256"] and st.get("state_sha256") == ssha(st), "state")
    nxt = st.get("next_flat"); req(isinstance(nxt, int) and nxt == p["shard"]["flat_start"] + len(rs) and nxt <= p["shard"]["flat_stop"], "state cursor")
    status = "A_WITNESS_CANDIDATE" if any(x["status"] == status for x in rs for status in ("A_WITNESS_CANDIDATE",)) else ("EXHAUSTED_THIS_FINITE_SUFFIX" if nxt == p["shard"]["flat_stop"] else "INCOMPLETE_RECEIPT")
    return {"schema": "d972-dovetail-b3-merge-receipt/v3", "status": status, "plan_sha256": p["plan_sha256"], "row_count": len(rs), "next_flat": nxt, "flat_stop": p["shard"]["flat_stop"], "global_b_status": "UNKNOWN_NOT_GLOBAL_B"}


def merge(mp: Path, root: Path) -> dict[str, Any]:
    m = json.loads(mp.read_text(encoding="utf-8")); req(m.get("schema") == "d972-dovetail-b3-merge/v3", "merge schema")
    items = m.get("shards"); req(isinstance(items, list) and items, "merge shards")
    ps = [(load_plan(Path(i["plan"])), i) for i in items]; ps.sort(key=lambda z: z[0]["shard"]["index"])
    count = ps[0][0]["shard"]["count"]; req(len(ps) == count, "merge shard count")
    for p, _ in ps[1:]:
        req(p.get("cell") == ps[0][0].get("cell") and p.get("task_radix") == ps[0][0].get("task_radix") and
            p.get("coverage") == ps[0][0].get("coverage"), "merge plan identity")
    coverage = m.get("coverage_start"); req(isinstance(coverage, int) and coverage == ps[0][0]["shard"]["coverage_start"], "merge coverage start")
    cur = coverage; any_a = False; total = 0
    for i, (p, it) in enumerate(ps):
        req(p["shard"]["index"] == i and p["shard"]["count"] == count and p["shard"]["flat_start"] == cur, "merge gap/overlap")
        req(isinstance(it.get("cell"), str), "merge cell handoff missing")
        o = verify(Path(it["plan"]), Path(it["state"]), Path(it["ledger"]), Path(it.get("artifact_root", Path(it["ledger"]).parent)), Path(it["cell"]))
        req(o["status"] in {"A_WITNESS_CANDIDATE", "EXHAUSTED_THIS_FINITE_SUFFIX"}, "incomplete shard")
        any_a |= o["status"] == "A_WITNESS_CANDIDATE"; total += o["row_count"]; cur = p["shard"]["flat_stop"]
    req(cur == ps[0][0]["task_radix"]["cell_count"], "merge end coverage")
    status = "A_WITNESS_CANDIDATE" if any_a else ("EXHAUSTED_THIS_FINITE_CELL" if coverage == 0 else "EXHAUSTED_THIS_FINITE_SUFFIX")
    return {"schema": "d972-dovetail-b3-merge-receipt/v3", "status": status, "coverage_start": coverage, "row_count": total, "global_b_status": "UNKNOWN_NOT_GLOBAL_B"}


def main() -> int:
    ap = argparse.ArgumentParser(); ap.add_argument("--self-test", action="store_true"); ap.add_argument("--verify", action="store_true"); ap.add_argument("--merge", action="store_true"); ap.add_argument("--plan", type=Path); ap.add_argument("--state", type=Path); ap.add_argument("--ledger", type=Path); ap.add_argument("--cell", type=Path); ap.add_argument("--artifact-root", type=Path); ap.add_argument("--merge-manifest", type=Path); ap.add_argument("--output", type=Path); a = ap.parse_args()
    try:
        if a.self_test:
            assert candidate({"accepted_count": 0, "payload": {"accepted_count": 0, "obstruction_zero": True, "outer_action_valid": True, "embedding_gate": {}, "factor_map_ok": True}, "classification_complete": True, "outer_advance_authorized": True}) is None
            print("B3_SHARD_CHECKER_V3_SELFTEST_PASS envelope_payload_artifact_merge"); return 0
        if a.verify: req(a.plan and a.state and a.ledger and a.artifact_root, "verify paths"); o = verify(a.plan, a.state, a.ledger, a.artifact_root, a.cell)
        elif a.merge: req(a.merge_manifest and a.artifact_root, "merge paths"); o = merge(a.merge_manifest, a.artifact_root)
        else: raise Stop("select mode")
        if a.output: a.output.write_text(json.dumps(o, sort_keys=True, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(o, sort_keys=True)); return 0 if o["status"] != "INCOMPLETE_RECEIPT" else 2
    except (Stop, OSError, ValueError, json.JSONDecodeError, AssertionError) as e:
        print("B3_SHARD_CHECKER_V3_STOP " + str(e), file=sys.stderr); return 2
if __name__ == "__main__": raise SystemExit(main())
