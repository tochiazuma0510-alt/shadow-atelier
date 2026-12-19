#!/usr/bin/env python3
"""Coordinator's linking-identity addendum (2026-08-22): connect
production(c) = target6_expr.grad_delta(e4,c) (the actual Sigma
implementation used by run_j/rank_V) to the 3 BARE per-context Fox
gradients already fixture-tested against the mathematician's closed form:

  production(c) == translate(bare_yz(c) - bare_xz(c), Cbar) + bare_xy(c)

where Cbar = f_yz.value(e4) * f_xz.value(e4)^{-1} (the same Cbar named in
target6's own formula s=Cbar([c]-[b])+[a], computed here via the actual
F-node .value(e4) using FIXED_WORD -- this is the "Ebar/E4 image of
FIXED_WORD" the coordinator refers to).

Tested first on c[2], then on all 28 Schreier generators.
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
X0, Y0, Z0 = cc.X0, cc.Y0, cc.Z0

order, schreier_words = cc.build_delta_schreier_pc(e4)

ss = sw.load_seedspan_module()
fixed_word = tuple(ss.FIXED_WORD)
f_xy = sw.F(tuple(X0), tuple(Y0), fixed_word)
f_xz = sw.F(tuple(X0), tuple(Z0), fixed_word)
f_yz = sw.F(tuple(Y0), tuple(Z0), fixed_word)
target6_expr = si.build_target6_expr(e4)

fbar_xz = f_xz.value(e4)
fbar_yz = f_yz.value(e4)
Cbar = e4.mul(fbar_yz, e4.inverse(fbar_xz))
print(f"Cbar computed (fbar_yz * fbar_xz^-1)")


def bare(c, ell, rho):
    return sw.fox_gradient_E4(sw.substitute2(list(c), list(ell), list(rho)), e4)


def check_one(c, label):
    bare_xy = bare(c, X0, Y0)
    bare_xz = bare(c, X0, Z0)
    bare_yz = bare(c, Y0, Z0)

    diff_yz_xz = sw.add_vec(bare_yz, sw.neg_vec(bare_xz))
    rhs = sw.add_vec(sw.translate_vec_E4(diff_yz_xz, Cbar, e4), bare_xy)
    rhs_pc = cc.collapse_e4_vec_to_pc(rhs)

    production = target6_expr.grad_delta(e4, c)
    production_pc = cc.collapse_e4_vec_to_pc(production)

    match = (rhs_pc == production_pc)
    print(f"{label}: match={match}")
    if not match:
        print(f"  production_pc={production_pc}")
        print(f"  rhs_pc       ={rhs_pc}")
    return match


c2 = schreier_words[2]
assert c2 == [1, 2, 2, 2, -1]
r0 = check_one(c2, "c[2]")

results = []
for i, c in enumerate(schreier_words):
    ok = check_one(c, f"c[{i}]")
    results.append(ok)

n_match = sum(results)
print(f"\nTOTAL: {n_match}/{len(schreier_words)} match")
print("LINKING_IDENTITY_DONE", {"n_match": n_match, "n_total": len(schreier_words)})
