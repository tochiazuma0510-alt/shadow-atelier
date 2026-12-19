"""PILOT-2 ben6 CONN-1 / CONN-2 : the independent arithmetic identification.

  (A) group theory of PSL(2,8) < PGammaL(2,8) < S_9  (cycle types by coset)
  (B) exact fibre polynomial f_{t_0}(v) in Z[v] for several rational t_0
  (C) Frobenius census: factorisation degree patterns of f_{t_0} mod p over many primes
  (D) CONN-1 (Gal = PGammaL(2,8)?) and CONN-2 (constant field = Q(zeta_9)^+ = 3.3.81.1?)
"""
import json, os, time, itertools
import sympy as sp

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J5 = json.load(open(os.path.join(REPO, "search", "certs", "pilot2_ben5_L7_v1_20260829.json")))
P1 = json.load(open(os.path.join(REPO, "scratchpad", "pilot2_s1_parse_out.json")))

out = {"schema": "pilot2-ben6-e-conn/v1"}

# =============================================================== (A) group theory
N = 9; ID = tuple(range(N))
def comp(a, b): return tuple(b[a[i]] for i in range(N))
def inv(a):
    r = [0]*N
    for i in range(N): r[a[i]] = i
    return tuple(r)
def conj(x, g): return comp(comp(inv(g), x), g)
def ctype(a):
    seen = [False]*N; o = []
    for i in range(N):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]:
                seen[j] = True; j = a[j]; l += 1
            o.append(l)
    return tuple(sorted(o, reverse=True))
def order(a):
    o, c = 1, a
    while c != ID:
        c = comp(c, a); o += 1
    return o

l1, l2, l3 = P1["passport_triples"][1]
x, y, z = (tuple(t-1 for t in l3), tuple(t-1 for t in l2), tuple(t-1 for t in l1))
assert comp(comp(x, y), z) == ID
G = {ID}; fr = [ID]
while fr:
    nf = []
    for h in fr:
        for g in (x, y):
            kk = comp(h, g)
            if kk not in G:
                G.add(kk); nf.append(kk)
    fr = nf
assert len(G) == 504
NG = [p for p in itertools.permutations(range(N)) if conj(x, p) in G and conj(y, p) in G]
NGs = set(NG)
grp = {"G_order": len(G), "N_S9_of_G_order": len(NG),
       "index": len(NG)//len(G)}
tG = {}; tOut = {}
for g in G:
    tG[ctype(g)] = tG.get(ctype(g), 0) + 1
for g in NG:
    if g not in G:
        tOut[ctype(g)] = tOut.get(ctype(g), 0) + 1
grp["cycle_types_in_PSL28"] = {str(list(k)): v for k, v in sorted(tG.items())}
grp["cycle_types_in_PGammaL_minus_PSL"] = {str(list(k)): v for k, v in sorted(tOut.items())}
grp["types_only_in_PSL"] = [list(k) for k in sorted(set(tG) - set(tOut))]
grp["types_only_outside_PSL"] = [list(k) for k in sorted(set(tOut) - set(tG))]
grp["types_in_both"] = [list(k) for k in sorted(set(tG) & set(tOut))]
grp["element_orders_PSL28"] = sorted(set(order(g) for g in G))
grp["element_orders_PGammaL28"] = sorted(set(order(g) for g in NG))
grp["PGammaL_inside_A9"] = all(sum(l-1 for l in ctype(g)) % 2 == 0 for g in NG)
out["part_A_group_theory"] = grp

# =============================================================== (B) exact fibre polynomials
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
a, v, b = sp.symbols("a v b")
sub = {X1: a, X2: v, X3: b, X4: 1}
Qa = sp.expand(Qf.subs(sub, simultaneous=True))
Ca = sp.expand(Cf.subs(sub, simultaneous=True))
Ba = sp.expand(Bf.subs(sub, simultaneous=True))
out["setup"] = {
    "chart": "X_4 = 1 ; (a,v,b) = (X1,X2,X3)/X4  -- the hyperplane X_4=0 meets X only in {P_0,R}",
    "Q_aff": str(Qa), "C_aff": str(Ca), "B_aff": str(Ba), "k": str(kk),
    "fibre_ideal": "< Q_aff , C_aff , k - t0*B_aff >  (= phi^{-1}(t0) in this chart)"}

def fibre_poly(t0):
    Fa = sp.expand(kk - sp.nsimplify(t0)*Ba)
    Gl = sp.groebner([Qa, Ca, Fa], a, b, v, order="lex", domain="QQ")
    gens = Gl.exprs
    uni = [g for g in gens if g.free_symbols <= {v}]
    rec = {"t0": str(t0), "n_gens": len(gens),
           "gen_var_sets": [sorted(str(s) for s in g.free_symbols) for g in gens]}
    if not uni:
        rec["shape_position"] = False; return rec, None
    f = sp.Poly(uni[-1], v)
    f = sp.Poly(sp.primitive(f)[1], v)                     # primitive integer polynomial
    if f.LC() < 0: f = sp.Poly(-f.as_expr(), v)
    rec["shape_position"] = (len(gens) == 3 and
                             all(sp.degree(g, a) <= 1 and sp.degree(g, b) <= 1 for g in gens))
    rec["degree"] = f.degree()
    rec["coeffs_desc"] = [int(c) for c in f.all_coeffs()]
    rec["irreducible_over_Q"] = bool(len(sp.factor_list(f.as_expr(), v)[1]) == 1
                                     and sp.factor_list(f.as_expr(), v)[1][0][1] == 1)
    rec["squarefree"] = bool(sp.degree(sp.gcd(f, sp.Poly(sp.diff(f.as_expr(), v), v)).as_expr(), v) == 0)
    D = sp.discriminant(f)
    rec["disc_is_square"] = bool(sp.sqrt(sp.Abs(D)).is_Integer and D > 0)
    rec["disc_factorisation"] = str(sp.factorint(int(D)))
    return rec, f

T0S = [sp.Integer(3), sp.Integer(5), sp.Integer(7), sp.Rational(1, 5), sp.Integer(-2), sp.Integer(2)]
fibres = {}
for t0 in T0S:
    t = time.time(); rec, f = fibre_poly(t0); rec["seconds"] = round(time.time()-t, 2)
    fibres[str(t0)] = rec
    if f is not None: rec["_poly"] = f
out["part_B_fibre_polynomials"] = {k: {kk2: vv for kk2, vv in r.items() if kk2 != "_poly"}
                                   for k, r in fibres.items()}
out["t0_2_is_a_fixed_point_of_the_S3_action"] = "phi o iota = phi/(phi-1) fixes t=2; the S_3-orbit of 2 is {2,1/2,-1}"

# =============================================================== (C) Frobenius census
def ddf_pattern(coeffs, p):
    """degree pattern of f mod p (f squarefree mod p).  coeffs: descending ints."""
    f = [c % p for c in coeffs[::-1]]          # ascending
    while f and f[-1] == 0: f.pop()
    n = len(f)-1
    if n != len(coeffs)-1: return None          # leading coeff vanished
    invlc = pow(f[-1], p-2, p)
    f = [(c*invlc) % p for c in f]
    def pmulmod(A, B):
        r = [0]*(len(A)+len(B)-1)
        for i, ai in enumerate(A):
            if ai:
                for j, bj in enumerate(B):
                    r[i+j] = (r[i+j] + ai*bj) % p
        # reduce mod f
        for i in range(len(r)-1, n-1, -1):
            c = r[i]
            if c:
                r[i] = 0
                for j in range(n):
                    r[i-n+j] = (r[i-n+j] - c*f[j]) % p
        return (r[:n] + [0]*n)[:n]
    def pgcd(A, B):
        A = A[:]; B = B[:]
        def norm(P):
            while P and P[-1] % p == 0: P.pop()
            return P
        A = norm([c % p for c in A]); B = norm([c % p for c in B])
        while B:
            iv = pow(B[-1], p-2, p)
            R = A[:]
            while len(R) >= len(B):
                c = (R[-1]*iv) % p; sh = len(R)-len(B)
                for j in range(len(B)):
                    R[sh+j] = (R[sh+j] - c*B[j]) % p
                R = norm(R)
                if not R: break
            A, B = B, R
        return A
    xq = [0, 1] + [0]*(n-2)
    # h = x^p mod f
    def ppow(base, e):
        r = [1]+[0]*(n-1); bs = base[:]
        while e:
            if e & 1: r = pmulmod(r, bs)
            bs = pmulmod(bs, bs); e >>= 1
        return r
    h = ppow(xq, p)
    rem = f[:]
    pat = []
    for d in range(1, n+1):
        hh = h[:]; hh[1] = (hh[1]-1) % p
        g = pgcd(rem[:], hh)
        dg = len(g)-1 if g else 0
        if dg > 0:
            pat += [d]*(dg//d)
            # rem := rem / g
            R = rem[:]; Qq = [0]*(len(R)-len(g)+1); iv = pow(g[-1], p-2, p)
            while len(R) >= len(g) and any(R):
                c = (R[-1]*iv) % p; sh = len(R)-len(g); Qq[sh] = c
                for j in range(len(g)):
                    R[sh+j] = (R[sh+j] - c*g[j]) % p
                while R and R[-1] % p == 0: R.pop()
            rem = Qq
            while rem and rem[-1] % p == 0: rem.pop()
        if len(rem)-1 <= 0: break
        if len(rem)-1 <= d:
            pat += [len(rem)-1]; rem = []; break
        h = ppow(h, p)
    if rem and len(rem)-1 > 0:
        pat += [len(rem)-1]
    return tuple(sorted(pat, reverse=True))

PSL_TYPES = set(tuple(k) for k in [tuple(sorted(t, reverse=True)) for t in
                                   [eval(s) for s in grp["cycle_types_in_PSL28"]]])
OUT_TYPES = set(tuple(k) for k in [tuple(sorted(t, reverse=True)) for t in
                                   [eval(s) for s in grp["cycle_types_in_PGammaL_minus_PSL"]]])
ALL_TYPES = PSL_TYPES | OUT_TYPES

PRIME_BOUND = 20000
primes = list(sp.primerange(2, PRIME_BOUND))
census = {}
for key in ["3", "5", "7", "1/5"]:
    rec = fibres[key]
    f = rec.get("_poly")
    if f is None: continue
    cs = [int(c) for c in f.all_coeffs()]
    D = int(sp.discriminant(f)); lc = cs[0]
    obs = {}; split = {"psl_only": [], "outside_only": [], "ambiguous": [], "alien": []}
    good = 0
    for p in primes:
        if lc % p == 0 or D % p == 0: continue
        pat = ddf_pattern(cs, p)
        if pat is None or sum(pat) != 9: continue
        good += 1
        obs[pat] = obs.get(pat, 0) + 1
        if pat in PSL_TYPES and pat not in OUT_TYPES: split["psl_only"].append(p)
        elif pat in OUT_TYPES and pat not in PSL_TYPES: split["outside_only"].append(p)
        elif pat in ALL_TYPES: split["ambiguous"].append(p)
        else: split["alien"].append(p)
    r = {"prime_bound": PRIME_BOUND, "good_primes": good,
         "observed_patterns": {str(list(k)): vv for k, vv in sorted(obs.items())},
         "all_observed_lie_in_PGammaL": all(k in ALL_TYPES for k in obs),
         "n_alien": len(split["alien"]), "alien_primes": split["alien"][:20],
         "n_psl_only": len(split["psl_only"]), "n_outside_only": len(split["outside_only"]),
         "n_ambiguous": len(split["ambiguous"]),
         "patterns_outside_PSL_observed": [list(k) for k in sorted(obs) if k in OUT_TYPES and k not in PSL_TYPES],
         "patterns_in_PSL_not_observed": [list(k) for k in sorted(PSL_TYPES) if k not in obs],
         "example_primes_outside_only": split["outside_only"][:15],
         "example_primes_psl_only": split["psl_only"][:15]}
    # CONN-2 : correlation with p = +-1 mod 9
    ok = bad = 0; bad_ex = []
    for p in split["psl_only"]:
        if p % 9 in (1, 8): ok += 1
        else: bad += 1; bad_ex.append(("psl_only", p, p % 9))
    for p in split["outside_only"]:
        if p % 9 in (1, 8): bad += 1; bad_ex.append(("outside_only", p, p % 9))
        else: ok += 1
    r["CONN2_unambiguous_primes"] = ok+bad
    r["CONN2_consistent"] = ok
    r["CONN2_violations"] = bad
    r["CONN2_violation_examples"] = bad_ex[:20]
    r["CONN2_rule"] = "Frob_p in PSL(2,8)  <=>  p = +-1 mod 9  (i.e. p splits completely in Q(zeta_9)^+)"
    # also test the rival cyclic cubic conductors
    rivals = {}
    for cond in [7, 9, 13, 19, 31, 37, 43, 61, 63, 67, 73, 79, 91, 97, 103, 109, 117, 127]:
        good2 = 0; tot = 0
        for p in split["psl_only"] + split["outside_only"]:
            if cond % p == 0: continue
            tot += 1
            cub = pow(p, (cond-1)//3, cond) == 1 if sp.isprime(cond) else None
            if cond == 9: cub = (p % 9 in (1, 8))
            elif cond == 63: cub = (p % 9 in (1, 8)) and pow(p % 7, 2, 7) == 1
            elif cond == 117: cub = None
            elif not sp.isprime(cond): cub = None
            if cub is None: tot -= 1; continue
            inpsl = p in set(split["psl_only"])
            if cub == inpsl: good2 += 1
        rivals[cond] = f"{good2}/{tot}"
    r["CONN2_rival_conductors_match_rate"] = rivals
    census[key] = r
out["part_C_frobenius_census"] = census

# same-splitting-field consistency: t0=3 and t0=-2 lie in the same S_3-orbit
if fibres["3"].get("_poly") is not None and fibres["-2"].get("_poly") is not None:
    c3 = [int(c) for c in fibres["3"]["_poly"].all_coeffs()]
    cm = [int(c) for c in fibres["-2"]["_poly"].all_coeffs()]
    D3 = int(sp.discriminant(fibres["3"]["_poly"])); Dm = int(sp.discriminant(fibres["-2"]["_poly"]))
    agree = dis = 0; ex = []
    for p in list(sp.primerange(2, 4000)):
        if c3[0] % p == 0 or cm[0] % p == 0 or D3 % p == 0 or Dm % p == 0: continue
        p1 = ddf_pattern(c3, p); p2 = ddf_pattern(cm, p)
        if p1 is None or p2 is None: continue
        if p1 == p2: agree += 1
        else: dis += 1; ex.append((p, list(p1), list(p2)))
    out["orbit_consistency_t0_3_vs_minus2"] = {
        "reason": "-2 = 1/(1-3) lies in the S_3-orbit of 3, and the S_3-action on X is Q-rational "
                  "(lemma RAT), so the two fibre polynomials must generate the SAME splitting field",
        "primes_compared": agree+dis, "agree": agree, "disagree": dis, "examples": ex[:10]}

path = os.path.join(REPO, "scratchpad", "pilot2_ben6_e_conn_out.json")
json.dump(out, open(path, "w"), indent=1, default=str)
print(json.dumps(out, indent=1, default=str))
print("WROTE", path)
