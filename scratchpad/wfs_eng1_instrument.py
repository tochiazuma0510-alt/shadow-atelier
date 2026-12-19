#!/usr/bin/env python3
"""
scratchpad/wfs_eng1_instrument.py -- 裁定730(4), per
docs/notes/weight_family_spectroscopy_design_v1_addendum_fgap3.md
(commit 9291134, sha256 de9dd9ffdb83d9d5046ac9cd282bfbc312452a9474e17ea93bdf3f9e9e2909d1)
SS6.4 の計装指示: 「sigma_m solver の restricted 構築段」に一時計装(印字のみ)
を入れ、k=11 と k=12 で nnz(restricted) と |all_keys| を実測する。

REPO NON-MODIFICATION: this script lives in scratchpad/ and only IMPORTS
search/aside1_run_single_prime.py and search/edim_semidirect_v1.py
UNCHANGED -- it calls their existing PUBLIC functions
(h_basis_at_k, nu_j_restricted_vectors) exactly as they already exist and
simply measures/prints properties of their RETURN VALUE (the `restricted`
list itself, and the union of its dict keys = "all_keys") in this wrapper.
No monkeypatching, no source modification, no new mathematical logic.

"k=11"/"k=12" here mean sigma_m_ambient's own m=11 and m=12 realizations
(the same pipeline already measured at m=11 taking ~662s/627MiB per
裁定706 -- this run re-measures it with nnz/|all_keys| added, and extends
one step further to m=12 as the next calibration point for extrapolating
to m=13, per addendum SS6.4's explicit request).

No S-side quantity is formed (S-WFS-4 discipline continued): only sigma_m
(A-side) realizations are computed. No cert is required (裁定730(4)
explicitly waives cert). No verdict language -- raw numbers only.
"""
import sys
import time

sys.path.insert(0, "search")
import edim_semidirect_v1 as ed
import aside1_run_single_prime as a1

try:
    import psutil
    import os
    _proc = psutil.Process(os.getpid())

    def peak_rss_bytes():
        return _proc.memory_info().peak_wset  # Windows: peak working set
except ImportError:
    def peak_rss_bytes():
        return None


PRIME = 2147483647  # same large "commissioned" prime used throughout the
# aside*/E-DIM series (coprime to 6, safe range for the existing mod-p
# pipeline) -- arbitrary choice for this instrumentation run (nnz/|all_keys|
# counts are prime-independent combinatorial facts of the ambient word
# structure, not prime-dependent numeric values).


def instrument(m):
    print(f"=== k={m}: START ===", flush=True)
    t0 = time.time()
    h_alg = ed.GradedLie(2, m, PRIME, sparse_degrees=set(range(1, m + 1)))
    t_build = time.time()
    print(f"k={m}: Lyndon/tree bases built, elapsed={t_build-t0:.1f}s "
          f"peak_rss_MB={peak_rss_bytes()/1e6 if peak_rss_bytes() else 'N/A'}", flush=True)

    H_dim, H_basis = a1.h_basis_at_k(m, h_alg, PRIME)
    t_hbasis = time.time()
    print(f"k={m}: H_basis built, H_dim={H_dim}, elapsed_this_step={t_hbasis-t_build:.1f}s "
          f"peak_rss_MB={peak_rss_bytes()/1e6 if peak_rss_bytes() else 'N/A'}", flush=True)

    restricted = a1.nu_j_restricted_vectors(m, h_alg, H_basis, PRIME)
    t_restricted = time.time()

    nnz = sum(len(d) for d in restricted)
    all_keys = set()
    for d in restricted:
        all_keys |= set(d.keys())

    peak_bytes = peak_rss_bytes()
    print(f"k={m}: restricted built (subspace_dim={len(restricted)} columns), "
          f"elapsed_this_step={t_restricted-t_hbasis:.1f}s", flush=True)
    print(f"k={m}: nnz(restricted) = {nnz}", flush=True)
    print(f"k={m}: |all_keys| = {len(all_keys)}", flush=True)
    print(f"k={m}: dim_h (Lyndon dimension at this degree) = {h_alg.dim[m]}", flush=True)
    print(f"k={m}: subspace_dim (H_dim, number of restricted columns) = {len(restricted)}", flush=True)
    print(f"k={m}: nnz/subspace_dim (avg nonzeros per column) = "
          f"{nnz/len(restricted) if restricted else 0:.1f}", flush=True)
    print(f"k={m}: total elapsed = {t_restricted-t0:.1f}s", flush=True)
    print(f"k={m}: peak_rss_MB = {peak_bytes/1e6 if peak_bytes else 'N/A'}", flush=True)
    print(f"=== k={m}: DONE ===", flush=True)
    return {"m": m, "nnz": nnz, "all_keys": len(all_keys), "dim_h": h_alg.dim[m],
            "subspace_dim": len(restricted), "elapsed_sec": t_restricted - t0,
            "peak_rss_MB": peak_bytes / 1e6 if peak_bytes else None}


def main():
    if len(sys.argv) < 2:
        print("usage: wfs_eng1_instrument.py <k1> [k2 ...]", file=sys.stderr)
        sys.exit(2)
    ks = [int(a) for a in sys.argv[1:]]
    results = []
    for k in ks:
        results.append(instrument(k))
    print("\n=== SUMMARY (raw values only, no verdict language) ===")
    for r in results:
        print(r)
    if len(results) == 2:
        r1, r2 = results
        if r1["nnz"] and r2["nnz"]:
            print(f"nnz growth ratio k={r1['m']}->k={r2['m']}: {r2['nnz']/r1['nnz']:.3f}")
        if r1["all_keys"] and r2["all_keys"]:
            print(f"|all_keys| growth ratio k={r1['m']}->k={r2['m']}: {r2['all_keys']/r1['all_keys']:.3f}")


if __name__ == "__main__":
    main()
