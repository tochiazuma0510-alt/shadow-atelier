#!/usr/bin/env python3
"""Minimal decisive test (commander/mathematician spec, 2026-08-22):
apply target6_expr.grad_delta to c = ell^3 (w=[1,1,1], the abstract
correction letter cubed, substituted per-F-node context automatically by
substitute2), and check whether the result lands in I^2*Lambda (i.e. has
NO gr^1 = weight-exactly-1 component) once projected via
project_vec_to_Ij(..., j=2).

Theory: nabla(x^3) = 1 + xbar + xbar^2 = (xbar-1)^2 in Z[Ebar], which is
manifestly in I^2 for ANY translation factor multiplying it -- so a TRUE
Sigma should show ZERO gr^1 leak here. If gr^1 is nonzero, the bug is in
how target6_expr's Mul/Inv chain assembles C-bar / [b] / [c] / [a] terms
(as flagged: is C-bar applied as a LEFT translation exactly once and
uniformly to (c-b), or does the naive product-word chain rule instead
give C-bar to (a) and no C-bar to (c), which are NOT the same object).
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

w = [1, 1, 1]  # c = ell^3

sigma = target6_expr.grad_delta(e4, w)
print(f"raw grad_delta(ell^3) nonzero terms: {len(sigma)}")
for (comp, elt), coeff in list(sigma.items())[:20]:
    pcvec = elt[1]
    wt = cc.monomial_weight(pcvec, weights) if any(pcvec) else 0
    print(f"  comp={comp} coeff={coeff} pcvec={list(pcvec)} elt_weight(as monomial-of-1s naive)={wt} is_identity={pcvec==tuple([0]*10)}")

# project via Ij basis, j=2 (monomials of weight < 2, i.e. weight 0 or 1)
monomials, index = cc.build_Ij_basis(2, weights)
sigma_pc = {(comp, elt[1]): coeff for (comp, elt), coeff in sigma.items()}
proj = cc.project_vec_to_Ij(sigma_pc, index)
print(f"\nprojected into Lambda/I^2 (dim monomials={len(monomials)}): nonzero terms = {len(proj)}")

# split by weight of the monomial index (weight 0 = identity/scalar part, weight 1 = gr^1)
gr0 = {}
gr1 = {}
for (comp, idx), coeff in proj.items():
    mono = monomials[idx]
    wt = cc.monomial_weight(mono, weights)
    if wt == 0:
        gr0[(comp, idx)] = coeff
    elif wt == 1:
        gr1[(comp, idx)] = coeff
    else:
        print(f"  UNEXPECTED weight {wt} at comp={comp} idx={idx} mono={mono}")

print(f"gr^0 (weight-0) nonzero terms: {len(gr0)} -> {gr0}")
print(f"gr^1 (weight-1) nonzero terms: {len(gr1)} -> {gr1}")
print("DECISIVE_TEST_RESULT", {"gr0_nonzero": len(gr0), "gr1_nonzero": len(gr1), "in_I2": len(gr1) == 0})
