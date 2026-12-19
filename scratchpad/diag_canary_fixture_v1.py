#!/usr/bin/env python3
"""Coordinator's 2 追補 (2026-08-22, post CV-9 fix):
1. Universal canary: D1([c]_t) = cbar - 1 = 0 for all 28 Schreier words x
   3 contexts (xy,xz,yz) -- a free sigma-is-a-cycle sanity check.
2. Regression fixture: c[2]=[1,2,2,2,-1]=x y^3 x^-1 closed-form check
   (mathematician's hand calc) against the ACTUAL production code path
   (F(...).grad_delta, the same method target6_expr's Mul-chain calls per
   Schreier generator).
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
print(f"n_schreier={len(schreier_words)}")

# ---- 1. universal canary D1([c]_t) = cbar - 1 = 0, 28 x 3 contexts ----
contexts = [("xy", X0, Y0), ("xz", X0, Z0), ("yz", Y0, Z0)]
identity_pc = e4.pc.one()
violations = []
for cname, ell, rho in contexts:
    for wi, c in enumerate(schreier_words):
        full_word = sw.substitute2(list(c), list(ell), list(rho))
        val = e4.eval(full_word)
        pcvec = val[1]
        if pcvec != identity_pc:
            violations.append((cname, wi, pcvec))
print(f"CANARY D1: checked {len(schreier_words)*3}, violations={len(violations)}")
for v in violations[:10]:
    print("  CANARY_VIOLATION", v)

# ---- 2. regression fixture: c[2] = [1,2,2,2,-1] = x y^3 x^-1 ----
c2 = schreier_words[2]
print(f"\nschreier_words[2] = {c2}  (expect [1, 2, 2, 2, -1])")
assert c2 == [1, 2, 2, 2, -1], f"index drift: schreier_words[2]={c2}"

# build the exact same 3 F-nodes as si.build_target6_expr, to test the
# PRODUCTION grad_delta path directly
ss = sw.load_seedspan_module()
fixed_word = tuple(ss.FIXED_WORD)
f_xy = sw.F(tuple(X0), tuple(Y0), fixed_word)
f_xz = sw.F(tuple(X0), tuple(Z0), fixed_word)
f_yz = sw.F(tuple(Y0), tuple(Z0), fixed_word)

for name, node in [("xy", f_xy), ("xz", f_xz), ("yz", f_yz)]:
    fbar = node.value(e4)
    is_identity = (fbar[1] == identity_pc)
    print(f"{name}: fbar_is_identity_pc={is_identity}")

x0_full = e4.eval(X0)
y0_full = e4.eval(Y0)
z0_full = e4.eval(Z0)
nabla_z0_full = sw.fox_gradient_E4(list(Z0), e4)
print(f"nabla_z0_full raw = {nabla_z0_full}")

def scalar_translate_sum(vec, group_elts):
    out = {}
    for g in group_elts:
        t = sw.translate_vec_E4(vec, g, e4)
        out = sw.add_vec(out, t)
    return out

# expected_xy = abar23 * (abar34-1)^2 * e6 = x0*y0^2 + x0*y0 + x0  (coeff 1 each), all at comp 6
e6_basis = {(6, e4.identity): 1}
g_xy = [e4.mul(x0_full, e4.mul(y0_full, y0_full)), e4.mul(x0_full, y0_full), x0_full]
expected_xy_full = scalar_translate_sum(e6_basis, g_xy)
expected_xy_pc = cc.collapse_e4_vec_to_pc(expected_xy_full)

# expected_xz = abar23 * (zbar0-1)^2 * nabla_z0
g_xz = [e4.mul(x0_full, e4.mul(z0_full, z0_full)), e4.mul(x0_full, z0_full), x0_full]
expected_xz_full = scalar_translate_sum(nabla_z0_full, g_xz)
expected_xz_pc = cc.collapse_e4_vec_to_pc(expected_xz_full)

# expected_yz = abar34 * (zbar0-1)^2 * nabla_z0
g_yz = [e4.mul(y0_full, e4.mul(z0_full, z0_full)), e4.mul(y0_full, z0_full), y0_full]
expected_yz_full = scalar_translate_sum(nabla_z0_full, g_yz)
expected_yz_pc = cc.collapse_e4_vec_to_pc(expected_yz_full)

# production computed values via F.grad_delta (actual code path used by
# target6_expr's Mul chain for each Schreier generator)
computed_xy_pc = cc.collapse_e4_vec_to_pc(f_xy.grad_delta(e4, c2))
computed_xz_pc = cc.collapse_e4_vec_to_pc(f_xz.grad_delta(e4, c2))
computed_yz_pc = cc.collapse_e4_vec_to_pc(f_yz.grad_delta(e4, c2))

# also the "bare" fox gradient (no fbar translation at all) for reference
bare_xy_pc = cc.collapse_e4_vec_to_pc(sw.fox_gradient_E4(sw.substitute2(c2, list(X0), list(Y0)), e4))
bare_xz_pc = cc.collapse_e4_vec_to_pc(sw.fox_gradient_E4(sw.substitute2(c2, list(X0), list(Z0)), e4))
bare_yz_pc = cc.collapse_e4_vec_to_pc(sw.fox_gradient_E4(sw.substitute2(c2, list(Y0), list(Z0)), e4))

print(f"\nexpected_xy_pc = {expected_xy_pc}")
print(f"computed_xy_pc (F.grad_delta, production) = {computed_xy_pc}")
print(f"bare_xy_pc (no fbar) = {bare_xy_pc}")
print(f"MATCH xy (production vs expected): {computed_xy_pc == expected_xy_pc}")
print(f"MATCH xy (bare vs expected): {bare_xy_pc == expected_xy_pc}")

print(f"\nexpected_xz_pc = {expected_xz_pc}")
print(f"computed_xz_pc (F.grad_delta, production) = {computed_xz_pc}")
print(f"bare_xz_pc (no fbar) = {bare_xz_pc}")
print(f"MATCH xz (production vs expected): {computed_xz_pc == expected_xz_pc}")
print(f"MATCH xz (bare vs expected): {bare_xz_pc == expected_xz_pc}")

print(f"\nexpected_yz_pc = {expected_yz_pc}")
print(f"computed_yz_pc (F.grad_delta, production) = {computed_yz_pc}")
print(f"bare_yz_pc (no fbar) = {bare_yz_pc}")
print(f"MATCH yz (production vs expected): {computed_yz_pc == expected_yz_pc}")
print(f"MATCH yz (bare vs expected): {bare_yz_pc == expected_yz_pc}")

print("\nFIXTURE_DONE")
