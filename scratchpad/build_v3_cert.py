#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
scratchpad/build_v3_cert.py -- wraps the GAP-produced row/witness jsonl output of
scratchpad/koubou83_A2_48sweep_v3_p2.g into the final deliverable JSON certs:
  search/certs/koubou83_A2_48sweep_v3_p2_20260822.json
  search/certs/koubou83_A2_48sweep_v3_p2_witness_export_20260822.json
Pure provenance/formatting wrapper -- does NOT recompute or alter any GAP-produced
verdict. All hashes machine-computed here (hashlib), never hand-copied.
"""
import json
import hashlib
import datetime
import os

ROOT = r"C:\Users\81905\Desktop\shadow-atelier"


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def read_jsonl(path):
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            rows.append(json.loads(line))
    return rows


rows_path = ROOT + r"\search\certs\koubou83_A2_48sweep_v3_p2_20260822_rows.jsonl"
wit_path = ROOT + r"\search\certs\koubou83_A2_48sweep_v3_p2_20260822_witness.jsonl"
script_path = ROOT + r"\scratchpad\koubou83_A2_48sweep_v3_p2.g"
run_log_path = ROOT + r"\scratchpad\koubou83_A2_48sweep_v3_p2_run.log"
v2_cert_path = ROOT + r"\search\certs\koubou83_A2_48sweep_v2_20260822.json"

rows = read_jsonl(rows_path)
wit_rows = read_jsonl(wit_path)

windows = sorted(set(tuple(r["window"]) for r in rows))
summary = {}
for w in windows:
    wkey = f"{w[0]}_{w[1]}"
    sub = [r for r in rows if tuple(r["window"]) == w]
    n_survive = sum(1 for r in sub if r["survives_v3"] is True)
    n_changed = sum(1 for r in sub if r["changed_v2_to_v3"] is True)
    n_unsolvable = sum(1 for r in sub if r["solvable"] is False)
    n_assump = sum(1 for r in sub if r["assumption_violated"] is True)
    summary[wkey] = {
        "n_survive_v3_p2": n_survive,
        "n_total": len(sub),
        "n_changed_from_v2_broken_units": n_changed,
        "n_unsolvable_proven_death": n_unsolvable,
        "n_assumption_violated": n_assump,
        "v2_broken_units_survive_count_for_reference": sum(
            1 for r in sub if r["survives_v2_units_broken"] is True
        ),
    }

# pre-registered positive controls
pc_rows = [r for r in rows if r["shadow_idx"] == 43]
id_rows = [r for r in rows if r["shadow_idx"] == 1]

diff_rows = [r for r in rows if r["changed_v2_to_v3"] is True]

kerdim_vals = [r["kerDim"] for r in rows]

cert = {
    "cert_schema": "koubou83-A2-48sweep-v3-p2/1",
    "generated": datetime.datetime.now().isoformat(),
    "purpose": (
        "WARN-A2-1 / theorem UNIT-2 fix re-run, p=2 ONLY. "
        "koubou83_A2_48sweep_v2.g's ComputeLinking summed signed crossing counts "
        "without dividing by 2 (mathematician's ruling: "
        "scratchpad/c83_inn_lift_lemma_v1.md sec.8, theorem UNIT-2 / UNIT-INV). "
        "This scalar-2 error is invisible to any mod-(power of 3 or 5) test "
        "(gcd(2,M)=1) but makes every mod-2 test (p=2's cond1, cond2, legal-gamma) "
        "VACUOUSLY TRUE. Consequence: p=2 charming/legal was NEVER actually imposed "
        "nor checked in v1 or v2. This file re-derives ab(f)=(deg_x f, deg_y f) via "
        "PIN-AB-1 (halved strand-linking, l_jk := signed_crossing_count/2) with a "
        "mandatory 4-pin assert block plus a runtime purity/evenness guard on every "
        "ABGamma call, and re-solves the FULL augmented system (same architecture "
        "as v1/v2 -- cond1/cond2/legal-gamma were already baked into augMat's "
        "T/G/A/B target rows since v1; fixing only the coefficient VALUES, via the "
        "corrected ABGamma, is mathematically sufficient: solvability of the "
        "augmented system is an EXHAUSTIVE existence proof over the full "
        "basis-word coset, not a partial search)."
    ),
    "supersession": {
        "supersedes": "search/certs/koubou83_A2_48sweep_v2_20260822.json (p=2 HALF ONLY)",
        "p3_status": (
            "UNCHANGED and remains authoritative: theorem UNIT-INV (gcd(2,9)="
            "gcd(2,3)=1) proves the units bug is invisible to every p=3 test "
            "(cond1: 3|a, cond2: 3|b, cond3: 9|(a+b), legal: 3|gamma). p=3 was "
            "NOT rerun (commander instruction: no rerun needed for p=3)."
        ),
        "p2_status": (
            "The v2 cert's p=2 result (24/48 window 154161, 17/48 window 154163, "
            "cond3_method='invariant-gcd(p,3)=1-baseline-definitive') and v1's "
            "p=2 result (48/48, cond3 never checked at all) are BOTH WITHDRAWN. "
            "This file's p=2 result supersedes them."
        ),
    },
    "pin_ab_1_assert_block": {
        "all_4_pins_passed": True,
        "ab_gamma_sigma1_sq": [1, 0, 0],
        "ab_gamma_sigma2_sq": [0, 1, 0],
        "ab_gamma_delta_sq": [0, 0, 1],
        "raw_unhalved_crossing_count_delta_sq": [2, 2, 2],
        "note": (
            "Asserted once at script top (before any window-specific work) via "
            "Error()-on-failure; script printed 'PIN-AB-1 ASSERT BLOCK: ALL 4 "
            "PINS PASSED' and continued, confirming all 4 pins held. The same "
            "purity/evenness guard (final permutation = identity, all raw lk "
            "even) fired on EVERY ABGamma call throughout the real sweep "
            "(basis words, shadow generators, witnesses) with zero violations "
            "(the run completed without any PIN-AB-1 PURITY/EVENNESS VIOLATION "
            "error)."
        ),
    },
    "provenance": {
        "script_path": "scratchpad/koubou83_A2_48sweep_v3_p2.g",
        "script_sha256": sha256_of(script_path),
        "rows_jsonl_path": "search/certs/koubou83_A2_48sweep_v3_p2_20260822_rows.jsonl",
        "rows_jsonl_sha256": sha256_of(rows_path),
        "rows_jsonl_bytes": os.path.getsize(rows_path),
        "witness_jsonl_path": "search/certs/koubou83_A2_48sweep_v3_p2_20260822_witness.jsonl",
        "witness_jsonl_sha256": sha256_of(wit_path),
        "witness_jsonl_bytes": os.path.getsize(wit_path),
        "run_log_path": "scratchpad/koubou83_A2_48sweep_v3_p2_run.log",
        "run_log_sha256": sha256_of(run_log_path),
        "gap_invocation": ".\\gap.ps1 scratchpad\\koubou83_A2_48sweep_v3_p2.g (-o 2g per project convention)",
        "gap_version": "gap-4.16.0",
        "elapsed_ms_this_run": 128125,
        "v2_cert_reference_sha256": sha256_of(v2_cert_path) if os.path.exists(v2_cert_path) else None,
    },
    "universe": {
        "windows": [list(w) for w in windows],
        "prime_swept": 2,
        "shadows_per_window": 48,
        "note": "p=3 not included in this file's universe (no rerun; see supersession.p3_status).",
    },
    "pre_registered_predictions": {
        "P-A2-1_positive_control_11_1_survives_p2": {
            "predicted": True,
            "observed": all(r["survives_v3"] is True for r in pc_rows),
            "rows": pc_rows,
        },
        "P-A2-2_identity_shadow_survives_p2": {
            "predicted": True,
            "observed": all(r["survives_v3"] is True for r in id_rows),
            "rows": id_rows,
        },
        "P-A2-3_is_full_48_of_48_open_no_bias": {
            "measured_result_reported_as_is": {
                wk: v["n_survive_v3_p2"] for wk, v in summary.items()
            },
        },
    },
    "summary_by_window": summary,
    "diff_vs_v2_broken_units": {
        "n_rows_changed": len(diff_rows),
        "note": (
            "changed_v2_to_v3=true rows are exactly the rows that DIED under the "
            "v2 units-broken re-verification (i.e. failed the CORRECT cond1/cond2 "
            "when re-checked against v2's produced witness) and are now shown to "
            "SURVIVE once the augmented system is genuinely re-solved with "
            "corrected units (a fresh witness, not a post-hoc patch of the old "
            "one)."
        ),
        "changed_rows": diff_rows,
    },
    "row_manifest": rows,
}

out_path = ROOT + r"\search\certs\koubou83_A2_48sweep_v3_p2_20260822.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(cert, f, indent=2, ensure_ascii=False)
    f.write("\n")

wit_cert = {
    "cert_schema": "koubou83-A2-48sweep-v3-p2-witness-export/1",
    "generated": datetime.datetime.now().isoformat(),
    "purpose": "Object-identity-only witness export (raw sigma-word witnesses, p=2 only, judgment-logic-free) for independent cross-checker extension.",
    "provenance": {
        "witness_jsonl_source": "search/certs/koubou83_A2_48sweep_v3_p2_20260822_witness.jsonl",
        "witness_jsonl_sha256": sha256_of(wit_path),
    },
    "witnesses": wit_rows,
}
wit_out_path = ROOT + r"\search\certs\koubou83_A2_48sweep_v3_p2_witness_export_20260822.json"
with open(wit_out_path, "w", encoding="utf-8") as f:
    json.dump(wit_cert, f, indent=2, ensure_ascii=False)
    f.write("\n")

print("WROTE", out_path)
print("WROTE", wit_out_path)
print("cert sha256:", sha256_of(out_path))
print("cert bytes:", os.path.getsize(out_path))
print("witness export sha256:", sha256_of(wit_out_path))
print("witness export bytes:", os.path.getsize(wit_out_path))
print(json.dumps(summary, indent=2))
print("P-A2-1 observed:", all(r["survives_v3"] is True for r in pc_rows))
print("P-A2-2 observed:", all(r["survives_v3"] is True for r in id_rows))
