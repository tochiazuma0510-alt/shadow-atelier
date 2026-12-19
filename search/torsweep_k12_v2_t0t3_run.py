#!/usr/bin/env python3
"""
torsweep_k12_v2_t0t3_run.py -- TOR-SWEEP stages T0-T3 at k=12, RERUN with the
saturated H_basis B' produced by torsweep_k12_v2_saturate.py (裁定745(5)(iv):
"飽和済み B′ で T0-T3 再走").

T0 (t_12^Z construction) is UNAFFECTED by the H_basis saturation defect (it
concerns a different Z-module entirely) -- carried forward BY VALUE from the
v1 cert (not merely by reference: this script re-asserts the same
witt2/witt3/t_rank/T-a canary values so a reader does not have to trust an
unchecked cross-reference), matching 裁定742's "canary inputs must be raw
exact data" discipline in spirit (T0's own numbers are exact ints, nothing
here is reduced).

T1 is re-recorded using the SATURATED B' (not the original v1 B): the exact
M@B'^T=0 check and the T-b minor-gcd canary are BOTH re-run against B'
(should now read sat_gcd==1 or fully-closed, confirmed already in the
saturate-stage cert, but re-verified here independently as the mandatory
canary-input discipline of 裁定742/743: this script takes the RAW saturated
integer matrix, not a derived boolean, and recomputes from scratch).

T2/T3 (rank of nu_12 o j restricted to H_12'=span(B'), 3-large-prime canary
T-c, dim S_12(Q) byproduct) are then run for the FIRST time on k=12 (v1
never reached T2/T3 -- it STOPped at T1's T-b failure). Calibration point
(裁定734/addendum_a): EXPECTED_H=112, EXPECTED_S=2.

No judgement words emitted (S-TOR-4): raw values/booleans only.
"""
import hashlib
import json
import os
import sys
import time

import numpy as np

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO_ROOT, "search"))
import edim_semidirect_v1 as ed  # noqa: E402
from torsweep_k12_run import sha256_of_file, row_dependency_mod_p  # noqa: E402

K = 12
EXPECTED_H = 112
EXPECTED_S = 2
WALLCLOCK_CAP_SECONDS = 3600
V1_CERT_PATH = os.path.join(REPO_ROOT, "search", "certs", "torsweep_k12_v1_20260807.json")
SATURATE_CERT_PATH = os.path.join(REPO_ROOT, "search", "certs",
                                   "torsweep_k12_v2_saturate_20260807.json")
RANK_PRIMES = [2147483647, 998244353, 1000000007]


def main():
    log = []
    t_start = time.time()

    def record(msg):
        line = f"[{time.time() - t_start:8.2f}s] {msg}"
        print(line, flush=True)
        log.append(line)

    record("loading v1 cert (T0, M) and v2_saturate cert (saturated B')")
    with open(V1_CERT_PATH, "r", encoding="utf-8") as f:
        v1 = json.load(f)
    with open(SATURATE_CERT_PATH, "r", encoding="utf-8") as f:
        sat = json.load(f)

    t0 = v1["stages"]["T0"]
    M = v1["stages"]["T1"]["M"]
    dim_h = v1["stages"]["T1"]["M_shape"][1]
    B = sat["H_basis_saturated"]
    H_rank = sat["H_rank"]
    assert H_rank == EXPECTED_H, (H_rank, EXPECTED_H)
    assert len(B) == H_rank and len(B[0]) == dim_h
    assert sat["stages"]["gcd_driven_loop"]["loop_closed"] is True
    record(f"loaded: H_rank={H_rank}, dim_h={dim_h}, "
           f"saturate_loop_closed={sat['stages']['gcd_driven_loop']['loop_closed']}, "
           f"final_sat_gcd_digits={sat['stages']['gcd_driven_loop']['final_sat_gcd_digits']}")

    cert = {
        "schema": "tor_sweep_k12_v2.1",
        "supersedes": "search/certs/torsweep_k12_v1_20260807.json",
        "input_certs": {
            "v1": "search/certs/torsweep_k12_v1_20260807.json",
            "v2_saturate": "search/certs/torsweep_k12_v2_saturate_20260807.json",
        },
        "supersedes_note": "T0-T3 rerun (裁定745(5)(iv)) with the saturated "
                            "H_basis B' from torsweep_k12_v2_saturate.py "
                            "(fixed the T-b defect: direct p-saturation at "
                            "g=632246415007 + gcd-driven closure loop, no "
                            "bounded candidate list).",
        "design_spec": "docs/notes/tor_sweep_design_v1.md",
        "ruling_refs": ["裁定736", "裁定737", "裁定741", "裁定742", "裁定743",
                         "裁定744", "裁定745"],
        "k": K,
        "generated_by": {
            "tool": "search/torsweep_k12_v2_t0t3_run.py",
            "python": sys.version,
            "numpy": np.__version__,
            "edim_semidirect_v1_sha256": sha256_of_file(
                os.path.join(REPO_ROOT, "search", "edim_semidirect_v1.py")),
            "torsweep_k12_v2_saturate_sha256": sha256_of_file(
                os.path.join(REPO_ROOT, "search", "torsweep_k12_v2_saturate.py")),
        },
        "stages": {},
        "canaries": {},
        "stop_rules": {},
    }

    # T0 -- carried forward by value from v1 (unaffected by the H-basis fix).
    cert["stages"]["T0"] = dict(t0)
    cert["canaries"]["T-a"] = {
        "carried_forward_from": "torsweep_k12_v1_20260807.json",
        "witt2_matches_lyndon_count": (t0["witt2"] == t0["lyndon2_count"]),
        "witt3_matches_lyndon_count": (t0["witt3"] == t0["lyndon3_count"]),
        "pass": (t0["witt2"] == t0["lyndon2_count"]) and (t0["witt3"] == t0["lyndon3_count"]),
    }
    record(f"T0: carried forward, witt2={t0['witt2']} witt3={t0['witt3']} "
           f"t_rank={t0['t_rank']}")

    # =========================================================================
    # T1 (re-verified against saturated B'): exact M@B'^T=0, T-b minor-gcd
    # canary re-derived from scratch on B' (not trusted from the saturate
    # cert's own summary).
    # =========================================================================
    record("T1 (re-verify on B'): exact M@B'^T residual")
    residual_nonzero = 0
    for brow in B:
        for mrow in M:
            s = sum(mrow[j] * brow[j] for j in range(dim_h))
            if s != 0:
                residual_nonzero += 1
    record(f"T1: M@B'^T residual_nonzero_entries={residual_nonzero} (expect 0)")

    from math import gcd
    import random
    random.seed(20260807)

    def independent_columns_modp(rows_as_matrix, p, order):
        pivots = {}
        selected = []
        for col in order:
            vec = {i: rows_as_matrix[i][col] % p for i in range(len(rows_as_matrix))
                   if rows_as_matrix[i][col] % p}
            while vec:
                piv = min(vec)
                old = pivots.get(piv)
                if old is None:
                    inv = pow(vec[piv], p - 2, p)
                    vec = {i: (v * inv) % p for i, v in vec.items() if v % p}
                    pivots[piv] = vec
                    selected.append(col)
                    break
                factor = vec[piv]
                for i, v in old.items():
                    nv = (vec.get(i, 0) - factor * v) % p
                    if nv:
                        vec[i] = nv
                    else:
                        vec.pop(i, None)
            if len(selected) == len(rows_as_matrix):
                break
        return selected

    from torsweep_k12_run import det_bareiss  # noqa: E402
    big_prime = RANK_PRIMES[0]
    orders = [list(range(dim_h))]
    for _ in range(3):
        o = list(range(dim_h))
        random.shuffle(o)
        orders.append(o)
    orders.append(list(reversed(range(dim_h))))
    minor_dets = []
    minor_col_sets = []
    seen = set()
    for order in orders:
        cols = independent_columns_modp(B, big_prime, order)
        if len(cols) != H_rank:
            continue
        key = tuple(sorted(cols))
        if key in seen:
            continue
        seen.add(key)
        submat = [[B[i][c] for c in cols] for i in range(H_rank)]
        d = det_bareiss(submat)
        minor_dets.append(d)
        minor_col_sets.append(cols)
        if len(minor_dets) >= 4:
            break
    sat_gcd_reverify = 0
    for d in minor_dets:
        sat_gcd_reverify = gcd(sat_gcd_reverify, abs(d))
    canary_Tb_pass = (sat_gcd_reverify == 1)
    record(f"T1: re-derived sat_gcd on B' = {sat_gcd_reverify} "
           f"(digits={len(str(sat_gcd_reverify))}), canary_Tb_pass={canary_Tb_pass}")

    cert["stages"]["T1"] = {
        "dim_h_ambient_lambda12": dim_h,
        "M_shape": [len(M), dim_h],
        "H_rank": H_rank,
        "H_basis": B,
        "H_rank_matches_expected_112": (H_rank == EXPECTED_H),
        "exact_kernel_residual_nonzero_entries": residual_nonzero,
        "reverified_sat_gcd_on_saturated_B": str(sat_gcd_reverify),
        "reverified_sat_gcd_digits": len(str(sat_gcd_reverify)),
        "reverified_minor_determinant_digit_counts": [len(str(d)) for d in minor_dets],
    }
    cert["canaries"]["T-b"] = {
        "method": "same gcd-of-minors canary as v1/T1, re-run from scratch "
                  "on the SATURATED B' (not trusting the saturate-stage "
                  "cert's own internal claim of closure).",
        "sat_gcd_digits": len(str(sat_gcd_reverify)),
        "pass": canary_Tb_pass,
    }

    if residual_nonzero != 0 or not canary_Tb_pass or H_rank != EXPECTED_H:
        cert["stop_rules"]["S-TOR-1"] = {
            "triggered": True,
            "reason": f"T1 re-verification on B' failed "
                      f"(residual_nonzero={residual_nonzero}, "
                      f"canary_Tb_pass={canary_Tb_pass}, H_rank={H_rank})",
        }
        write_cert(cert, log)
        record("STOP: T1 re-verification failed")
        return

    # =========================================================================
    # T2/T3: N_12 = nu_12 o j |_H', rank via 3 large primes (canary T-c),
    # dim S_12(Q) byproduct. FIRST time this runs for k=12 (v1 never reached
    # here).
    # =========================================================================
    record("T2/T3: start (rank_nu_j_on_subspace_ambient x 3 primes) on B'")
    t23_start = time.time()
    per_prime = {}
    for q in RANK_PRIMES:
        subspace_basis_modq = np.array(
            [[v % q for v in row] for row in B], dtype=np.int64).T
        assert subspace_basis_modq.shape == (dim_h, H_rank)
        h_alg2_q = ed.GradedLie(2, K, q)
        t_q0 = time.time()
        r_q = ed.rank_nu_j_on_subspace_ambient(K, h_alg2_q, subspace_basis_modq, q)
        t_q_elapsed = time.time() - t_q0
        nu_cert = getattr(h_alg2_q, "_last_nu_rank_certificate", {})
        per_prime[str(q)] = {
            "rank": int(r_q),
            "elapsed_seconds": t_q_elapsed,
            "restricted_dense_bytes": nu_cert.get("restricted_dense_bytes"),
            "ambient_dim": nu_cert.get("ambient_dim"),
            "domain_dim": nu_cert.get("domain_dim"),
        }
        record(f"T2/T3: q={q} rank={r_q} elapsed={t_q_elapsed:.2f}s")

    ranks = [per_prime[str(q)]["rank"] for q in RANK_PRIMES]
    canary_Tc_pass = (len(set(ranks)) == 1)
    r_prime = ranks[0] if canary_Tc_pass else None
    dim_S_Q = (H_rank - r_prime) if r_prime is not None else None
    S_regression_match = (dim_S_Q == EXPECTED_S) if dim_S_Q is not None else False

    t23_elapsed = time.time() - t23_start
    cert["stages"]["T2_T3"] = {
        "per_prime": per_prime,
        "ranks_agree": canary_Tc_pass,
        "r_prime": r_prime,
        "dim_S_Q_byproduct": dim_S_Q,
        "dim_S_Q_matches_expected_2": S_regression_match,
        "elapsed_seconds": t23_elapsed,
    }
    cert["canaries"]["T-c"] = {
        "ranks_by_prime": {str(q): per_prime[str(q)]["rank"] for q in RANK_PRIMES},
        "pass": canary_Tc_pass,
    }
    record(f"T2/T3: r_prime={r_prime} dim_S_Q={dim_S_Q} "
           f"(expected {EXPECTED_S}, match={S_regression_match}) "
           f"canary_Tc_pass={canary_Tc_pass} elapsed={t23_elapsed:.2f}s")

    if not canary_Tc_pass:
        cert["stop_rules"]["S-TOR-1"] = {
            "triggered": True,
            "reason": "LATTICE_CANARY_FAIL (T-c, 3-prime rank disagreement)",
        }
        write_cert(cert, log)
        record("STOP: S-TOR-1 (T-c failed)")
        return

    if not S_regression_match:
        cert["stop_rules"]["S-TOR-2"] = {
            "triggered": True,
            "reason": f"dim_S_Q={dim_S_Q} != EXPECTED_S={EXPECTED_S}",
        }
        write_cert(cert, log)
        record("STOP: S-TOR-2 (dim_S_Q regression mismatch)")
        return

    total_elapsed = time.time() - t_start
    cert["stop_rules"]["S-TOR-3"] = {
        "wallclock_cap_seconds": WALLCLOCK_CAP_SECONDS,
        "total_elapsed_seconds": total_elapsed,
        "within_cap": total_elapsed <= WALLCLOCK_CAP_SECONDS,
    }
    cert["stop_rules"]["S-TOR-4"] = {
        "note": "no judgement words emitted anywhere in this cert; raw "
                "values and booleans only",
    }
    cert["total_elapsed_seconds"] = total_elapsed
    write_cert(cert, log)
    record(f"DONE. total_elapsed={total_elapsed:.2f}s")


def write_cert(cert, log_lines):
    cert["run_log"] = log_lines
    out_dir = os.path.join(REPO_ROOT, "search", "certs")
    date_str = time.strftime("%Y%m%d")
    out_path = os.path.join(out_dir, f"torsweep_k12_v2_{date_str}.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(cert, f, indent=2, ensure_ascii=False, default=str)
    print(f"cert written: {out_path}", flush=True)


if __name__ == "__main__":
    main()
