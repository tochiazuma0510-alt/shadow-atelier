#!/usr/bin/env python3
"""
torsweep_k12_tb_close.py -- closes the k=12 T-b saturation-canary gap left
open in torsweep_k12_v1_20260807.json (T1's naive trial-division-based
sat_gcd factoring hit a 1169-digit UNFACTORED_COFACTOR, exactly the same
class of problem already solved for k=11's T4/T5 gcd_abs in
torsweep_k11_close_v1_4.py, per 裁定736/737/741/742/743).

Method (裁定741-743-corrected 全列適応 Howell, reused verbatim from the k=11
closure script's now-debugged core, imported not re-derived): B (the
saturation-refined H_basis, H_rank=112 x dim_h=335, embedded exactly in the
v1 cert's stages.T1.H_basis) is itself the object whose SATURATION is in
question -- unlike the k=11 T4/T5 case (where H_rank=62 > r_prime=60 and a
2-row kernel had to be shown to vanish), here the claim to prove is simply
"B has full row rank (=H_rank=112) simultaneously mod every prime factor of
sat_gcd" -- i.e. target r_prime = H_rank exactly, so a 'success' outcome
needs no separate zero-check step (all rows become pivots, nothing left
over). This is precisely what howell_unit_pivot_mod_M_batch/close_modulus_
full already do when called with r_prime == H_rank -- reused directly.

Outcomes (same three-way TOR-DET/裁定737(3) structure):
  (i)   all H_rank=112 rows get a unit pivot mod sat_gcd -> every prime
        factor of sat_gcd is confirmed NOT to divide B's true saturation
        index -> d_true=1 -> T-b PASSES, closing the gap without ever
        factoring the 1169-digit cofactor.
  (ii)  a split reveals a free factor of sat_gcd -> recurse on the pieces.
  (iii) fewer than 112 pivots achievable even using ALL 335 columns ->
        genuine evidence that B (as refined) is NOT actually saturated at
        some prime -- STOP, raw values only, no judgement word, escalate.

Also runs the same mandatory reconstruction-adjacent canary discipline
(裁定742/743 lesson): since B here IS the "true exact" object (already
embedded pre-any-modular-reduction in the v1 cert, verified there via
M@B^T=0 and 3-prime rank cross-check = 112), there is no separate
"exact reconstruction" step to canary-gate here -- but the SAME mod-p
rank-of-B sanity check is run anyway, on a couple of already-confirmed-
divides-nothing small primes, purely as a repeat of the discipline (belt
and suspenders, cheap given B is tiny: 112x335).
"""
import hashlib
import json
import os
import sys
import time
from math import gcd

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO_ROOT, "search"))
from torsweep_k11_run import ext_gcd, sha256_of_file, row_dependency_mod_p  # noqa: E402
from torsweep_k11_close_v1_4 import (  # noqa: E402
    howell_unit_pivot_mod_M_batch, close_modulus_full,
    rank_streaming_modp_from_rows,
)

K = 12
EXPECTED_H = 112
V1_CERT_PATH = os.path.join(REPO_ROOT, "search", "certs", "torsweep_k12_v1_20260807.json")


def main():
    log = []
    t_start = time.time()

    def record(msg):
        line = f"[{time.time() - t_start:8.2f}s] {msg}"
        print(line, flush=True)
        log.append(line)

    record("loading torsweep_k12_v1 cert (T1's embedded B=H_basis, sat_gcd)")
    with open(V1_CERT_PATH, "r", encoding="utf-8") as f:
        v1 = json.load(f)
    t1 = v1["stages"]["T1"]
    B = t1["H_basis"]
    H_rank = t1["H_rank"]
    assert H_rank == EXPECTED_H, (H_rank, EXPECTED_H)
    dim_h = t1["M_shape"][1]
    assert len(B) == H_rank and len(B[0]) == dim_h
    sat_gcd = int(t1["saturation_gcd_of_minors"])
    record(f"loaded: H_rank={H_rank}, dim_h={dim_h}, sat_gcd digits={len(str(sat_gcd))}")

    cert = {
        "schema": "tor_sweep_k12_v1.1",
        "supersedes": "search/certs/torsweep_k12_v1_20260807.json",
        "supersedes_note": "closes the T-b saturation-canary gap left open "
                            "in v1 (naive trial-division factoring of "
                            "sat_gcd hit a 1169-digit UNFACTORED_COFACTOR) "
                            "using the same 裁定741-743-corrected full-"
                            "column adaptive-pivot Howell elimination "
                            "already validated for k=11's T4/T5 closure "
                            "(search/torsweep_k11_close_v1_4.py, imported "
                            "not re-derived -- this is search-internal code "
                            "reuse, not a crosscheck/search violation: the "
                            "independent checker crosscheck/ never imports "
                            "either script).",
        "design_spec": "docs/notes/tor_sweep_design_v1.md",
        "ruling_refs": ["裁定736", "裁定737", "裁定741", "裁定742", "裁定743"],
        "k": K,
        "generated_by": {
            "tool": "search/torsweep_k12_tb_close.py",
            "python": sys.version,
            "torsweep_k11_run_sha256": sha256_of_file(
                os.path.join(REPO_ROOT, "search", "torsweep_k11_run.py")),
            "torsweep_k11_close_v1_4_sha256": sha256_of_file(
                os.path.join(REPO_ROOT, "search", "torsweep_k11_close_v1_4.py")),
            "torsweep_k12_run_sha256": sha256_of_file(
                os.path.join(REPO_ROOT, "search", "torsweep_k12_run.py")),
        },
        "target_sat_gcd": str(sat_gcd),
        "target_sat_gcd_digits": len(str(sat_gcd)),
        "stages": {},
    }

    # =========================================================================
    # Sanity canary (裁定742/743 discipline, cheap repeat): rank of B mod a
    # couple of small primes must equal H_rank (B already verified via
    # M@B^T=0 and 3-large-prime rank cross-check in v1; this just re-uses
    # the same TRUE (not derived/reduced) B data as a quick sanity pass
    # before the expensive-ish Howell run).
    # =========================================================================
    record("SANITY CANARY: rank of B mod small primes must equal H_rank "
           f"(={H_rank})")
    canary_results = {}
    canary_primes = [2, 3, 5]
    canary_passed = True
    B_rows_as_dicts = [{j: v for j, v in enumerate(row) if v != 0} for row in B]
    for p in canary_primes:
        r = rank_streaming_modp_from_rows(B_rows_as_dicts, H_rank, p)
        ok = (r == H_rank)
        canary_results[str(p)] = {"rank": r, "expected": H_rank, "pass": ok}
        record(f"  rank(B) mod {p} = {r} (expected {H_rank}, pass={ok})")
        if not ok:
            canary_passed = False
    cert["stages"]["sanity_canary"] = {
        "canary_primes": canary_primes,
        "results_by_prime": canary_results,
        "all_pass": canary_passed,
    }
    if not canary_passed:
        cert["stop_rules"] = {"S-TOR-1": {
            "triggered": True,
            "reason": "SANITY_CANARY_FAIL -- rank(B) mod a small prime != "
                      "H_rank; B itself (already embedded/verified in v1) "
                      "appears inconsistent. STOP before Howell."}}
        write_cert(cert, log)
        record("STOP: sanity canary failed")
        return

    # =========================================================================
    # Main closure: full-column adaptive-pivot Howell elimination mod
    # sat_gcd, target r_prime = H_rank (ALL rows must pivot -- no "extra"
    # dependent rows here, unlike the k=11 N_11 case).
    # =========================================================================
    record(f"MAIN CLOSURE: full-column Howell mod sat_gcd ({len(str(sat_gcd))} "
           f"digits), target = H_rank = {H_rank} (every row must pivot)")
    cols = {j: [B[i][j] % sat_gcd for i in range(H_rank)] for j in range(dim_h)}
    t_howell_start = time.time()
    closures = close_modulus_full(cols, sat_gcd, H_rank, H_rank, record)
    t_howell_elapsed = time.time() - t_howell_start
    all_success = all(c["status"] == "success" for c in closures)
    STOP_STATUSES = {"insufficient_FULL_COLUMNS", "anomaly_unit_witness_beyond_rank"}
    any_stop = any(c["status"] in STOP_STATUSES for c in closures)

    product_check = 1
    for c in closures:
        product_check *= int(c["modulus"])
    assert product_check == sat_gcd, (product_check, sat_gcd)

    cert["stages"]["Tb_closure"] = {
        "live_column_count": len(cols),
        "H_rank": H_rank,
        "r_prime_target": H_rank,
        "closures": closures,
        "all_pieces_resolved_success": all_success,
        "any_stop_evidence": any_stop,
        "elapsed_seconds": t_howell_elapsed,
    }
    record(f"MAIN CLOSURE: all_pieces_resolved_success={all_success} "
           f"any_stop_evidence={any_stop} elapsed={t_howell_elapsed:.2f}s")
    record(f"closures={closures}")

    if any_stop:
        cert.setdefault("stop_rules", {})["QUAR-TOR"] = {
            "triggered": True,
            "note": "Tb_closure gave stop-evidence on at least one piece of "
                    "sat_gcd -- per QUAR-TOR SS5.3 this is raw evidence "
                    "only, no judgement word is written here; 司令塔 "
                    "disposition required.",
        }
        cert["total_elapsed_seconds"] = time.time() - t_start
        write_cert(cert, log)
        record("STOP: Tb_closure has stop-evidence -- NOT proceeding to T2/T3")
        return

    # T-b now PASSES: record it in the same shape as torsweep_k12_run.py's
    # own T-b canary field, so the cert is self-describing without needing
    # to cross-reference v1.
    cert["canaries"] = {
        "T-b": {
            "method": "全列適応pivot Howell消去 mod sat_gcd (裁定737(3)/741-"
                      "743), target r_prime=H_rank -- closes without "
                      "factoring the 1169-digit cofactor that blocked v1's "
                      "naive trial-division approach.",
            "sat_gcd_digits": len(str(sat_gcd)),
            "pass": True,
        },
    }

    cert["total_elapsed_seconds"] = time.time() - t_start
    write_cert(cert, log)
    record(f"DONE. T-b CLOSED. total_elapsed={cert['total_elapsed_seconds']:.2f}s")


def write_cert(cert, log_lines):
    cert["run_log"] = log_lines
    out_dir = os.path.join(REPO_ROOT, "search", "certs")
    date_str = time.strftime("%Y%m%d")
    out_path = os.path.join(out_dir, f"torsweep_k12_v1_1_{date_str}.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(cert, f, indent=2, ensure_ascii=False, default=str)
    print(f"cert written: {out_path}", flush=True)


if __name__ == "__main__":
    main()
