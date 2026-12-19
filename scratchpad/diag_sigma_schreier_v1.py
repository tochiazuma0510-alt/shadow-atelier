#!/usr/bin/env python3
"""Follow-up to diag_sigma_x3_v1.py (which PASSED: c=ell^3 gives zero gr^1
leak). Now apply the SAME gr^1-leak test to each of the 28 REAL Schreier
generators (already independently confirmed to be genuine elements of
K=ker(F2->Delta) via diag_schreier_v1.py: 0/28 exponent violations, 0/28
identity violations). If leak appears on the real generators but not on
ell^3, that isolates the bug to something specific about the Schreier
words' structure (length / mixed letters / etc.), not the basic Mul/Inv
chain machinery.
"""
import sys
from pathlib import Path
REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "search"))
sys.path.insert(0, str(REPO_ROOT / "crosscheck"))

import koubou158_sweep_v2 as sw
import koubou158_sigma_image_v1 as si
import check_koubou158_L3_radical_v1 as cc

e4, colgen, q3 = sw.load_e4_checked()
weight_check = cc.verify_weight_function(q3)
weights = weight_check["weights"]

target6_expr = si.build_target6_expr(e4)
order, schreier_words = cc.build_delta_schreier_pc(e4)

monomials, index = cc.build_Ij_basis(2, weights)
print(f"n_schreier={len(schreier_words)} dim_I2_monomials={len(monomials)}")

leak_count = 0
for i, w in enumerate(schreier_words):
    sigma = target6_expr.grad_delta(e4, w)
    sigma_pc = {(comp, elt[1]): coeff for (comp, elt), coeff in sigma.items()}
    proj = cc.project_vec_to_Ij(sigma_pc, index)
    gr1 = {}
    for (comp, idx), coeff in proj.items():
        mono = monomials[idx]
        wt = cc.monomial_weight(mono, weights)
        if wt == 1:
            gr1[(comp, idx)] = coeff
    leaks = len(gr1) > 0
    if leaks:
        leak_count += 1
    print(f"  c[{i}] len={len(w)} word={w} gr1_nonzero={len(gr1)} leak={leaks}" + (f" gr1={gr1}" if leaks else ""))

print(f"\nTOTAL: {leak_count}/{len(schreier_words)} Schreier generators leak into gr^1")
