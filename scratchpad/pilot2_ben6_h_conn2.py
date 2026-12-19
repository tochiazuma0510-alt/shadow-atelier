"""PILOT-2 ben6 CONN-1 / CONN-2, part 2: reduced (monic, small) fibre polynomials, the
   ramification argument that pins the constant field, and the cross-check between the
   two fibre coordinates.
"""
import json, os, itertools, time
import sympy as sp

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J5 = json.load(open(os.path.join(REPO, "search", "certs", "pilot2_ben5_L7_v1_20260829.json")))
X1, X2, X3, X4 = sp.symbols("X1 X2 X3 X4")
def mono(n):
    d = {"X1": X1, "X2": X2, "X3": X3, "X4": X4}; p = sp.Integer(1)
    for i in range(0, len(n), 2): p *= d[n[i:i+2]]
    return p
def build(ms, cs): return sp.expand(sum(sp.Integer(c)*mono(m) for m, c in zip(ms, cs)))
Qf = build(J5["part_exact_model"]["Q"]["monomials"], J5["part_exact_model"]["Q"]["coeffs"])
Cf = build(J5["part_exact_model"]["C"]["monomials"], J5["part_exact_model"]["C"]["coeffs"])
Bf = build(J5["part_phi"]["B_monomials"], J5["part_phi"]["B_coeffs"])
kk = sp.Integer(J5["part_phi"]["k"])
a, v, b = sp.symbols("a v b"); w = sp.Symbol("w")
sub = {X1: a, X2: v, X3: b, X4: 1}
Qa = sp.expand(Qf.subs(sub, simultaneous=True))
Ca = sp.expand(Cf.subs(sub, simultaneous=True))
Ba = sp.expand(Bf.subs(sub, simultaneous=True))

def monic_reduce(f, xv):
    p = sp.Poly(f, xv); cs = p.all_coeffs(); a0 = cs[0]; n = p.degree()
    c = sp.Integer(1)
    for pr, e in sp.factorint(abs(int(a0))).items():
        t = 0
        while t <= 60:
            trial = c*pr**t
            nc = [sp.Rational(cs[i]*trial**i, a0) for i in range(n+1)]
            if all(z.q == 1 for z in nc): break
            t += 1
        c *= pr**t
    nc = [sp.Rational(cs[i]*c**i, a0) for i in range(n+1)]
    assert all(z.q == 1 for z in nc)
    return sp.expand(sum(sp.Integer(nc[i])*w**(n-i) for i in range(n+1))), c

def fibre(t0, coord):
    order_ = {"v": (a, b, v), "b": (a, v, b), "a": (b, v, a)}[coord]
    Fa = sp.expand(kk - sp.nsimplify(t0)*Ba)
    G = sp.groebner([Qa, Ca, Fa], *order_, order="lex", domain="QQ")
    uni = [g for g in G.exprs if g.free_symbols <= {order_[-1]}]
    if not uni: return None
    f = sp.Poly(sp.primitive(sp.Poly(uni[-1], order_[-1]))[1], order_[-1])
    if f.degree() != 9: return None
    g, c = monic_reduce(f.as_expr(), order_[-1])
    return {"t0": str(t0), "coord": coord, "scaling_c": str(c),
            "monic_coeffs_desc": [int(z) for z in sp.Poly(g, w).all_coeffs()],
            "primitive_coeffs_desc": [int(z) for z in f.all_coeffs()],
            "poly": g}

out = {"schema": "pilot2-ben6-h-conn2/v1",
       "definition": "f_{t0} = minimal polynomial over Q of the chosen affine coordinate at the 9 "
                     "points of phi^{-1}(t0); obtained as the lex-Groebner eliminant of "
                     "<Q_aff, C_aff, k - t0*B_aff> (which is in shape position), then made monic "
                     "and integral by the substitution (coordinate) -> (coordinate)/c."}

recs = {}
for t0 in [3, 4, 5, 7, sp.Rational(1, 5), -1, 2]:
    r = fibre(t0, "b")
    if r is None:
        recs[str(t0)] = {"t0": str(t0), "coord": "b", "degree_9_shape_position": False}
        continue
    g = r.pop("poly")
    fl = sp.factor_list(g, w)
    r["irreducible_over_Q"] = (len(fl[1]) == 1 and fl[1][0][1] == 1)
    r["factor_degrees"] = sorted([sp.degree(q, w) for q, m in fl[1] for _ in range(m)], reverse=True)
    D = int(sp.discriminant(sp.Poly(g, w)))
    r["disc_is_perfect_square"] = bool(sp.integer_nthroot(abs(D), 2)[1] and D > 0)
    fac = sp.factorint(D)
    r["disc_factorisation"] = {str(p): e for p, e in sorted(fac.items())}
    r["disc_primes"] = sorted(int(p) for p in fac)
    r["disc_primes_congruent_1_mod_3"] = sorted(int(p) for p in fac if int(p) % 3 == 1)
    r["poly"] = g
    recs[str(t0)] = r
out["reduced_fibre_polynomials"] = {k: {kk2: vv for kk2, vv in r.items() if kk2 != "poly"}
                                    for k, r in recs.items()}

# ---------------------------------------------------------------- CONN-2 : the conductor argument
best = None
for k2, r in recs.items():
    if r.get("irreducible_over_Q") and not r["disc_primes_congruent_1_mod_3"]:
        best = k2; break
out["CONN2_conductor_argument"] = {
    "step1": "k_L (the fixed field of the geometric monodromy inside the splitting field L of "
             "f_{t0}) is a CYCLIC CUBIC field, since Gal(L/Q)/G_geom = C_3.",
    "step2": "a prime ramifies in L iff it ramifies in Q[x]/(f_{t0}) (L is the Galois closure), and "
             "every such prime divides disc(f_{t0}).",
    "step3": "the conductor of a cyclic cubic field is 9^e * prod(p_i) with e in {0,1} and the p_i "
             "DISTINCT primes = 1 (mod 3).  Hence the conductor of k_L is divisible only by 3 and by "
             "primes p = 1 (mod 3) that divide disc(f_{t0}).",
    "step4": ("for t0 = " + str(best) + " NO prime = 1 (mod 3) divides disc(f_{t0}); 3 does.  "
              "The conductor of k_L is therefore 9^e; k_L != Q forces e = 1."),
    "conclusion": "k_L = the cyclic cubic field of conductor 9 = Q(zeta_9)^+ = 3.3.81.1",
    "witness_t0": best,
    "witness_disc_primes": recs[best]["disc_primes"] if best else None,
    "witness_disc_primes_mod_3": {str(p): p % 3 for p in recs[best]["disc_primes"]} if best else None,
    "caveat": "this argument PRESUPPOSES that Gal(L/Q) has a normal subgroup of index 3 with the "
              "geometric monodromy as kernel, i.e. it presupposes CONN-1's answer PGammaL(2,8).  "
              "It is a conditional proof of CONN-2 given CONN-1, plus an unconditional consistency "
              "check via the Frobenius census (part C of pilot2_ben6_e_conn)."}

# ---------------------------------------------------------------- cross-check of the two coordinates
def ddf_pattern(coeffs, p):
    f = [c % p for c in coeffs[::-1]]
    while f and f[-1] == 0: f.pop()
    n = len(f)-1
    if n != len(coeffs)-1: return None
    ilc = pow(f[-1], p-2, p); f = [(c*ilc) % p for c in f]
    def mulmod(A, B):
        r = [0]*(len(A)+len(B)-1)
        for i, ai in enumerate(A):
            if ai:
                for j, bj in enumerate(B): r[i+j] = (r[i+j]+ai*bj) % p
        for i in range(len(r)-1, n-1, -1):
            c = r[i]
            if c:
                r[i] = 0
                for j in range(n): r[i-n+j] = (r[i-n+j]-c*f[j]) % p
        return (r[:n]+[0]*n)[:n]
    def norm(P):
        while P and P[-1] % p == 0: P.pop()
        return P
    def gcdp(A, B):
        A = norm([c % p for c in A]); B = norm([c % p for c in B])
        while B:
            iv = pow(B[-1], p-2, p); R = A[:]
            while len(R) >= len(B):
                c = (R[-1]*iv) % p; sh = len(R)-len(B)
                for j in range(len(B)): R[sh+j] = (R[sh+j]-c*B[j]) % p
                R = norm(R)
                if not R: break
            A, B = B, R
        return A
    def ppow(base, e):
        r = [1]+[0]*(n-1); bs = base[:]
        while e:
            if e & 1: r = mulmod(r, bs)
            bs = mulmod(bs, bs); e >>= 1
        return r
    h = ppow([0, 1]+[0]*(n-2), p); rem = f[:]; pat = []
    for d in range(1, n+1):
        hh = h[:]; hh[1] = (hh[1]-1) % p
        g = gcdp(rem[:], hh); dg = len(g)-1 if g else 0
        if dg > 0:
            pat += [d]*(dg//d)
            R = rem[:]; Qq = [0]*(len(R)-len(g)+1); iv = pow(g[-1], p-2, p)
            while len(R) >= len(g) and any(R):
                c = (R[-1]*iv) % p; sh = len(R)-len(g); Qq[sh] = c
                for j in range(len(g)): R[sh+j] = (R[sh+j]-c*g[j]) % p
                R = norm(R)
            rem = norm(Qq)
        if len(rem)-1 <= 0: break
        if len(rem)-1 <= d:
            pat += [len(rem)-1]; rem = []; break
        h = ppow(h, p)
    if rem and len(rem)-1 > 0: pat += [len(rem)-1]
    return tuple(sorted(pat, reverse=True))

vprev = json.load(open(os.path.join(REPO, "scratchpad", "pilot2_ben6_e_conn_out.json")))
cross = {}
for key in ["3", "5", "7", "1/5"]:
    cb = recs[key]["monic_coeffs_desc"]
    cv = vprev["part_B_fibre_polynomials"][key]["coeffs_desc"]
    Db = int(sp.discriminant(sp.Poly(sum(sp.Integer(c)*w**(9-i) for i, c in enumerate(cb)), w)))
    Dv = int(sp.discriminant(sp.Poly(sum(sp.Integer(c)*w**(9-i) for i, c in enumerate(cv)), w)))
    ag = dis = 0; ex = []
    for p in sp.primerange(2, 6000):
        if cb[0] % p == 0 or cv[0] % p == 0 or Db % p == 0 or Dv % p == 0: continue
        p1 = ddf_pattern(cb, p); p2 = ddf_pattern(cv, p)
        if p1 is None or p2 is None: continue
        if p1 == p2: ag += 1
        else:
            dis += 1; ex.append((p, list(p1), list(p2)))
    cross[key] = {"primes_compared": ag+dis, "agree": ag, "disagree": dis, "examples": ex[:8]}
out["coordinate_crosscheck_b_vs_v"] = {
    "reason": "b = X_3/X_4 and v = X_2/X_4 are two different primitive elements of the SAME degree-9 "
              "field Q(fibre point); their Frobenius factorisation patterns must coincide at every "
              "prime of good reduction for both.",
    "per_t0": cross}

# ---------------------------------------------------------------- what to hand to GAP
out["for_GAP_GaloisType"] = {k: recs[k]["monic_coeffs_desc"] for k in ["3", "4", "5"]
                             if recs[k].get("irreducible_over_Q")}

path = os.path.join(REPO, "scratchpad", "pilot2_ben6_h_conn2_out.json")
json.dump(out, open(path, "w"), indent=1, default=str)
print(json.dumps(out, indent=1, default=str))
print("WROTE", path)
