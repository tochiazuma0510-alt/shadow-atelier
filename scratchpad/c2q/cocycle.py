# -*- coding: utf-8 -*-
"""Cocycle law test:  c2(g1 o g2) == c2(g1) + lambda(g1)^2 * c2(g2)  (mod d)
tested on the certificates' own composition_table."""
import json, os
exec(open("dcalc_lib.py", encoding="utf-8").read())
ROOT = r"C:\Users\81905\Desktop\shadow-atelier"

for n, cf in [(4,"K4.v1.json"),(8,"K8.v1.json"),(12,"K12.v1.json"),(16,"K16.v1.json"),(3,"K3.v1.json")]:
    X, Y, N = dihedral_window(n)
    P = closure([X, Y], N); g2, g3, _ = lower_central(P, N, [X, Y])
    d = len(g2)//len(g3); cbar = comm(X, Y)
    cert = json.load(open(os.path.join(ROOT,"certificates",cf), encoding="utf-8"))
    sh = cert["shadows"]; tbl = cert.get("composition_table")
    if not tbl:
        print("K^(%d): no composition_table" % n); continue
    c2 = []
    for s in sh:
        F = ident(N)
        for (L,e) in s["f_word"]:
            F = mul(F, powr(X if L=="x" else Y, e))
        c2.append(c2_class(F, cbar, g3, d, N))
    print("K^(%d) d=%d  table entries=%d  sample entry=%s" % (n, d, len(tbl), json.dumps(tbl[0])))
    bad = 0; tested = 0
    for ent in tbl:
        if isinstance(ent, dict):
            i, j, k = ent.get("i"), ent.get("j"), ent.get("k", ent.get("result"))
        else:
            i, j, k = ent[0], ent[1], ent[2]
        lam1 = 2*sh[i]["m"]+1
        lhs = c2[k] % d
        rhs = (c2[i] + lam1*lam1*c2[j]) % d
        tested += 1
        if lhs != rhs: bad += 1
    print("   cocycle law  c2(i o j) = c2(i) + lam_i^2 c2(j) mod d :  tested=%d  FAIL=%d" % (tested, bad))
