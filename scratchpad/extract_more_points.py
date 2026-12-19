"""
Independent (from-scratch) extraction of a couple more machine-picked
(a,p,f6) candidates from certificates/mb/ninfty-branch-search-bound3.json's
stage1_pass_details, WITHOUT importing mb-ninfty-branch-search.mjs (unlike
search/certs/ep_first_run/extract_beta.mjs, which reuses that file's
factorCheckNinfty). f6 and the Pell constant C are recovered here purely
via sympy exact polynomial division: a^2 = f6*p^2 + C, quotient=f6 (must
be monic depressed degree 6), remainder=C (must be a nonzero constant).
"""
import json
import hashlib
import sympy as sp

x = sp.symbols('x')

CERT_PATH = "C:/Users/81905/Desktop/shadow-atelier/certificates/mb/ninfty-branch-search-bound3.json"

with open(CERT_PATH, "rb") as f:
    raw = f.read()
source_sha256 = hashlib.sha256(raw).hexdigest()
cert = json.loads(raw.decode("utf-8"))
details = cert["stage1_pass_details"]
assert len(details) == cert["stage1_passes"]

def poly(coeffs):
    return sum(sp.Rational(c) * x**i for i, c in enumerate(coeffs))

results = []
picked = 0
idx = 0
while picked < 2 and idx < len(details):
    d = details[idx]
    idx += 1
    a_coeffs = [d["a0"], d["a1"], d["a2"], d["a3"], d["a4"], d["a5"]]
    p_coeffs = [d["p0"], d["p1"], d["p2"]]
    a_expr = poly(a_coeffs)
    p_expr = poly(p_coeffs)
    a2 = sp.expand(a_expr**2)
    p2 = sp.expand(p_expr**2)
    q, r = sp.div(a2, p2, x)
    q_poly = sp.Poly(q, x)
    if q_poly.degree() != 6 or q_poly.all_coeffs()[0] != 1:
        continue  # not monic degree-6 quotient, skip (independent re-derivation failed to reproduce a valid f6)
    r_s = sp.expand(r)
    if r_s == 0 or not r_s.is_constant():
        continue
    f6_coeffs_low_to_high = [str(c) for c in q_poly.all_coeffs()[::-1]]
    picked += 1
    results.append({
        "source_index_in_stage1_pass_details": idx - 1,
        "raw": d,
        "candidate": {
            "a": [str(sp.Rational(c)) for c in a_coeffs],
            "p": [str(sp.Rational(c)) for c in p_coeffs],
            "f6": f6_coeffs_low_to_high,
            "cHatMu": str(r_s),
        },
    })

out = {
    "role": "independent extraction of 2 more machine-picked stage1-pass candidates (own Pell-division re-derivation, no import of mb-ninfty-branch-search.mjs)",
    "source_cert_path": "certificates/mb/ninfty-branch-search-bound3.json",
    "source_cert_sha256": source_sha256,
    "extraction_rule": "first-in-file-order entries of stage1_pass_details whose a^2 div p^2 (sympy exact) gives a monic degree-6 quotient and a nonzero constant remainder, scanned sequentially from index 0",
    "results": results,
}
print(json.dumps(out, indent=2, sort_keys=True))
