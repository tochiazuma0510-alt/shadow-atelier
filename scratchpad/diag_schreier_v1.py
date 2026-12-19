#!/usr/bin/env python3
"""Diagnostic: check the 28 Schreier generators from
crosscheck/check_koubou158_L3_radical_v1.py's build_delta_schreier_pc().

(i) exponent sum mod 3 of each generator word (count of letter=1 minus
    letter=-1, and count of letter=2 minus letter=-2), should be (0,0) mod 3.
(ii) each generator word, evaluated via mul3 with g[1],g[2], should map to
    the identity element of Delta (i.e. genuinely lie in K = ker(F2->Delta)).
"""
import sys
from pathlib import Path
REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "search"))
sys.path.insert(0, str(REPO_ROOT / "crosscheck"))

import koubou158_sweep_v2 as sw
import check_koubou158_L3_radical_v1 as cc

e4, colgen, q3 = sw.load_e4_checked()

x0v = e4.eval(cc.X0)[1]
y0v = e4.eval(cc.Y0)[1]
z0v = e4.eval(cc.Z0)[1]
g = {1: (x0v, x0v, y0v), 2: (y0v, z0v, z0v)}
identity3 = (e4.pc.one(),) * 3

def mul3(a, b):
    return tuple(e4.pc.mul(a[i], b[i]) for i in range(3))

order, schreier_words = cc.build_delta_schreier_pc(e4)
print(f"n_Delta={len(order)} n_schreier={len(schreier_words)}")

exp_violations = []
identity_violations = []
for i, w in enumerate(schreier_words):
    e1 = sum(1 for l in w if l == 1) - sum(1 for l in w if l == -1)
    e2 = sum(1 for l in w if l == 2) - sum(1 for l in w if l == -2)
    ok_exp = (e1 % 3 == 0) and (e2 % 3 == 0)
    if not ok_exp:
        exp_violations.append((i, w, e1 % 3, e2 % 3))

    cur = identity3
    for l in w:
        if l == 1:
            cur = mul3(cur, g[1])
        elif l == -1:
            cur = mul3(cur, (e4.pc.inverse(g[1][0]), e4.pc.inverse(g[1][1]), e4.pc.inverse(g[1][2])))
        elif l == 2:
            cur = mul3(cur, g[2])
        elif l == -2:
            cur = mul3(cur, (e4.pc.inverse(g[2][0]), e4.pc.inverse(g[2][1]), e4.pc.inverse(g[2][2])))
        else:
            raise RuntimeError(f"unexpected letter {l}")
    if cur != identity3:
        identity_violations.append((i, w, cur))

print(f"exp_violations: {len(exp_violations)} / {len(schreier_words)}")
for v in exp_violations[:10]:
    print("  EXP_VIOLATION", v)

print(f"identity_violations: {len(identity_violations)} / {len(schreier_words)}")
for v in identity_violations[:10]:
    print("  IDENTITY_VIOLATION", v[0], v[1])

print("DIAG_DONE", {"exp_violations": len(exp_violations), "identity_violations": len(identity_violations)})
