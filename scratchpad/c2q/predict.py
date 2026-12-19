# -*- coding: utf-8 -*-
"""Theorem C2-FIN test:  3*c2 == m(m+1)/2  (mod d)   on the 2-power windows K^(4),K^(8),K^(16)
(arithmetical by 2405 Thm 5.3) and on the mixed window K^(12).
PREDICTION is computed from m alone (theorem), MEASUREMENT from f_word alone.
"""
import json, os
exec(open("dcalc_lib.py", encoding="utf-8").read())

ROOT = r"C:\Users\81905\Desktop\shadow-atelier"

for n, cf in [(4, "K4.v1.json"), (8, "K8.v1.json"), (12, "K12.v1.json"), (16, "K16.v1.json"),
              (3, "K3.v1.json"), (6, "K6.v1.json"), (36, "K36.v1.json")]:
    X, Y, N = dihedral_window(n)
    P = closure([X, Y], N)
    g2, g3, _ = lower_central(P, N, [X, Y])
    d = len(g2)//len(g3)
    cbar = comm(X, Y)
    cert = json.load(open(os.path.join(ROOT, "certificates", cf), encoding="utf-8"))
    shadows = cert["shadows"]
    invs = cert["target"]["invariants"]
    print("=== K^(%d)  |P|=%d  d=%d  N_ord=%d  #shadows=%d  (cert derived_order=%s) ==="
          % (n, len(P), d, invs["N_ord"], len(shadows), invs.get("derived_order")))
    nfail = 0; ncharm = 0
    seen = {}
    for i, sh in enumerate(shadows):
        m = sh["m"]
        F = ident(N)
        for (L, e) in sh["f_word"]:
            F = mul(F, powr(X if L == "x" else Y, e))
        ing2 = F in g2
        ncharm += 1 if ing2 else 0
        c2 = c2_class(F, cbar, g3, d, N) if ing2 else None
        pred_rhs = (m*(m+1)//2) % d          # theorem RHS
        lhs = (3*c2) % d if c2 is not None else None
        ok = (lhs == pred_rhs)
        nfail += 0 if ok else 1
        lam = 2*m+1
        qr_ok = ((lam*lam - (24*c2+1)) % (8*d) == 0) if c2 is not None else None
        seen.setdefault((m % d if d else 0), set()).add(c2)
        if len(shadows) <= 24 or not ok:
            print("   idx=%-2d m=%-2d lam=%-3d c2=%s  3c2 mod d=%s  m(m+1)/2 mod d=%s  %s   lam^2==24c2+1 mod 8d: %s"
                  % (i, m, lam, c2, lhs, pred_rhs, "OK" if ok else "**FAIL**", qr_ok))
    print("   charming(in gamma2(P)): %d/%d    relation failures: %d" % (ncharm, len(shadows), nfail))
    print()
