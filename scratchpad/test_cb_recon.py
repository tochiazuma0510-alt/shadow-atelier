import sys, time, json
sys.path.insert(0, "search")
import cb_recon_common as cb

per_k = cb.load_beta_k_kernels()

# --- validate f_k reindexing against canon for k=12,16,18,20 ---
canon = {
    12: {(8, 2): 1, (2, 8): -1, (6, 4): -3, (4, 6): 3},
    16: {(12, 2): 2, (2, 12): -2, (10, 4): -7, (4, 10): 7, (8, 6): 11, (6, 8): -11},
}
for k in (12, 16):
    polys = cb.f_k_period_polynomials(k, per_k)
    print(f"k={k} f_k={polys[0]}")
    print(f"  matches canon: {polys[0] == canon[k]}")

# --- validate e_f construction against known e_12 (118 terms) ---
t0 = time.time()
f12 = cb.f_k_period_polynomials(12, per_k)[0]
f0, f1, remzero = cb.deriv_f0_f1(f12)
print("remainder_zero:", remzero, "f0=", f0, "f1=", f1)
eA = cb.build_e_f_route_A(f0, f1)
eB = cb.build_e_f_route_B(f0, f1)
print("route A == route B:", eA == eB)
print("n_terms:", len(eA), "expect 118")
print("elapsed:", time.time() - t0)

# compare against committed e12 second-system data
ref = json.load(open("search/certs/e12_blind_derivation_raw_20260807.json", encoding="utf-8"))
ref_terms = {tuple(w): c for w, c in ref["terms"]}
match = (eA == ref_terms)
print("matches committed e12 result exactly:", match)
if not match:
    only_a = set(eA) - set(ref_terms)
    only_ref = set(ref_terms) - set(eA)
    print("only in new:", list(only_a)[:5])
    print("only in ref:", list(only_ref)[:5])
    mism = [(k, eA[k], ref_terms[k]) for k in set(eA) & set(ref_terms) if eA[k] != ref_terms[k]]
    print("mismatches:", mism[:5])
