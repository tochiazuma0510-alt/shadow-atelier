#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""falsifier 3rd forpost -- INDEPENDENT re-derivation of CONNECT ben2's V2/V3/V4/V5/V7.

No import of connect_ben1_conv.py or connect_ben2_*.py.  GF(8) is rebuilt with
log/antilog tables (a different algorithm from the workshop's carryless multiply),
permutations are rebuilt here, the rosters are read straight from the frozen certs.

G1  Xbar, Ybar from the GF(8) marking; RMIR and L by exhaustive S_9 search
G2  rosters: sizes, hashes, and the (a mod 3, d_00 mod 3) -> roster lookup table
G3  the dihedral window and the (star)_dih solve; the closed form d_00 = e_dih
G4  the 18-cell three-prime run, recomputed from scratch
G5  the destructive controls, re-run independently
G6  p = 7 end to end in F_{7^9}
G7  vacuity / discriminating-power probes of my own devising
"""
from fractions import Fraction as Fr
import itertools, json, os, hashlib

ROOT = r"C:\Users\81905\Desktop\shadow-atelier"
def rd(rel):
    with open(os.path.join(ROOT, rel.replace("/", os.sep)), encoding="utf-8") as fh:
        return json.load(fh)
OUT = {}
def P(*a): print(*a)

# ------------------------------------------------------------------ permutations
N = 9
IDP = tuple(range(N))
def mul(a, b):        # GAP left-to-right: apply a, then b
    return tuple(b[a[i]] for i in range(N))
def inv(a):
    r = [0] * N
    for i in range(N): r[a[i]] = i
    return tuple(r)
def power(a, n):
    n %= N if a != IDP else 1
    r = IDP
    for _ in range(n % 100): r = mul(r, a)
    return r
def pw(a, n, ordr=None):
    r = IDP
    n = n % (ordr if ordr else 9999)
    for _ in range(n): r = mul(r, a)
    return r
def conj(a, b):       # a^b = b^-1 a b
    return mul(mul(inv(b), a), b)
def ordr(a):
    k, r = 1, a
    while r != IDP:
        r = mul(r, a); k += 1
    return k
def ctype(p):
    seen, out = set(), []
    for i in range(N):
        if i in seen: continue
        l, j = 0, i
        while j not in seen:
            seen.add(j); l += 1; j = p[j]
        out.append(l)
    return tuple(sorted(out, reverse=True))
def one(p): return [x + 1 for x in p]
def zero(v): return tuple(x - 1 for x in v)

# ------------------------------------------------------------------ G1  GF(8)
# log/antilog tables generated from the primitive element x = 2, x^3 = x+1
ANTI = [1] * 8
for i in range(1, 7):
    v = ANTI[i - 1] << 1
    if v & 8: v ^= 0b1011
    ANTI[i] = v
ANTI = ANTI[:7]
LOG = {ANTI[i]: i for i in range(7)}
def g8mul(a, b):
    if a == 0 or b == 0: return 0
    return ANTI[(LOG[a] + LOG[b]) % 7]
def g8inv(a):
    return ANTI[(-LOG[a]) % 7]
assert g8mul(2, 2) == 4 and g8mul(4, 2) == 3        # x^2 = 4, x^3 = x+1 = 3
def mat2perm(M):
    (a, b), (c, d) = M
    im = [0] * 9
    im[0] = 0 if c == 0 else 1 + g8mul(a, g8inv(c))
    for u in range(8):
        num = g8mul(a, u) ^ b
        den = g8mul(c, u) ^ d
        im[1 + u] = 0 if den == 0 else 1 + g8mul(num, g8inv(den))
    return tuple(im)

S = mat2perm([[1, 0], [1, 1]])
T = mat2perm([[4, 3], [1, 5]])
W = mul(S, inv(T))
XB = mul(W, W)
YB = mul(mul(inv(S), XB), S)
ZB_BEN1 = inv(mul(XB, YB))
Z_CEN = inv(mul(YB, XB))
P("G1  Xbar (1-based image list) =", one(XB), " order", ordr(XB), " type", ctype(XB))
P("G1  Ybar                      =", one(YB), " order", ordr(YB), " type", ctype(YB))
P("G1  spec sec.2.1 frozen Xbar = (8,5,2,1,9,7,4,3,6) matches image list :",
  one(XB) == [8, 5, 2, 1, 9, 7, 4, 3, 6])
P("G1  spec sec.2.1 frozen Ybar = (2,6,7,5,8,4,1,9,3) matches image list :",
  one(YB) == [2, 6, 7, 5, 8, 4, 1, 9, 3])
PSL = set()
st = [IDP]
while st:
    g = st.pop()
    if g in PSL: continue
    PSL.add(g); st.append(mul(g, XB)); st.append(mul(g, YB))
P("G1  |<Xbar,Ybar>| =", len(PSL), "  Xbar*Ybar*Zbar_ben1 = id :", mul(mul(XB, YB), ZB_BEN1) == IDP,
  "  z_census*Ybar*Xbar = id :", mul(mul(Z_CEN, YB), XB) == IDP)
SH = tuple((j + 1) % 9 for j in range(9))
INVL = tuple((-j) % 9 for j in range(9))
mir = [g for g in itertools.permutations(range(9))
       if conj(XB, g) == inv(XB) and conj(YB, g) == inv(YB)]
P("G1  #(g in S_9 inverting both Xbar,Ybar) =", len(mir), " RMIR =", one(mir[0]))
RMIR = mir[0]
Ls = [g for g in itertools.permutations(range(9)) if conj(SH, g) == XB]
Ls2 = [g for g in Ls if conj(INVL, g) == RMIR]
P("G1  L pin (i) count =", len(Ls), "  (i)+(ii) count =", len(Ls2), "  L =", one(Ls2[0]))
L = Ls2[0]
P("G1  frozen spec values reproduced: RMIR == (6,2,5,7,3,1,4,9,8) :",
  one(RMIR) == [6, 2, 5, 7, 3, 1, 4, 9, 8], "  L == (2,5,9,6,7,4,1,8,3) :",
  one(L) == [2, 5, 9, 6, 7, 4, 1, 8, 3])
Y_GEOM = mul(mul(L, YB), inv(L))
P("G1  Y_geom = L Ybar L^-1 =", one(Y_GEOM), " (spec frozen prediction (4,8,9,6,7,2,1,3,5))")
OUT["G1"] = {"Xbar": one(XB), "Ybar": one(YB), "RMIR": one(RMIR), "L": one(L),
             "Y_geom": one(Y_GEOM), "psl_order": len(PSL)}

# ------------------------------------------------------------------ G2  rosters
art = rd("search/certs/d972_b4_word_key_artifact_v1_20260816.json")
rows = []
for r in art["rows"]:
    key = r[1]
    rows.append({"m": key[0], "d27": tuple(tuple(x) for x in key[1]), "pi": zero(key[2])})
rec = rd("search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json")
cands = {c["candidate_id"]: c for c in rec["finite_index3_census"]["nonnormal_candidates"]}
NN09 = cands["IDX3-NN-09"]["row_indices"]
NN12 = cands["IDX3-NN-12"]["row_indices"]
S09, S12 = set(NN09), set(NN12)
P("")
P("G2  rows =", len(rows), " |NN09| =", len(S09), " |NN12| =", len(S12),
  " |cap| =", len(S09 & S12), " |symdiff| =", len(S09 ^ S12))
# roster hash identification -- try the plausible canonicalisations
def try_hashes(lst):
    cands_ = {}
    cands_["json_compact"] = hashlib.sha256(json.dumps(lst, separators=(",", ":")).encode()).hexdigest()
    cands_["json_spaced"] = hashlib.sha256(json.dumps(lst).encode()).hexdigest()
    cands_["comma"] = hashlib.sha256(",".join(map(str, lst)).encode()).hexdigest()
    cands_["comma_sorted"] = hashlib.sha256(",".join(map(str, sorted(lst))).encode()).hexdigest()
    cands_["gap_list"] = hashlib.sha256(("[ " + ", ".join(map(str, lst)) + " ]").encode()).hexdigest()
    cands_["newline"] = hashlib.sha256("\n".join(map(str, lst)).encode()).hexdigest()
    return cands_
tgt09 = cands["IDX3-NN-09"]["row_indices_sha256"]
hit = [k for k, v in try_hashes(NN09).items() if v == tgt09]
P("G2  NN-09 row_indices_sha256 target =", tgt09[:24], "...")
P("G2  reproduced by canonicalisation  :", hit if hit else "NONE of the 6 tried")
OUT["roster_hash_scheme"] = hit
if hit:
    sch = hit[0]
    P("G2  NN-12 reproduced with the same scheme :",
      try_hashes(NN12)[sch] == cands["IDX3-NN-12"]["row_indices_sha256"])
    OUT["roster_hash_NN12_ok"] = try_hashes(NN12)[sch] == cands["IDX3-NN-12"]["row_indices_sha256"]
P("G2  cert-declared NN09 hash prefix matches the receipt field :",
  tgt09 == "4042644557996fd70c0a6bcf0b375d8ad7e26181838fe4d2ea828fdbaeb8b4fd")

def kappa(m): return ((m + 1) if m % 2 else (-m)) % 9
X18 = sorted({r["m"] for r in rows})
famB = {mul(pw(XB, a), pw(YB, (-a) % 9)): a for a in range(9)}
pim = {}
for r in rows: pim.setdefault(r["m"], set()).add(r["pi"])
mono = [m for m in X18 if pim[m] == set(famB)]
P("G2  X18 =", X18, "  monomial layers =", mono)
shape_rot = all(x[1] == 0 for r in rows for x in r["d27"])
shape_neg = all((r["d27"][0][0] + r["d27"][1][0]) % 9 == 0 for r in rows)
shape_kap = all(r["d27"][2][0] == kappa(r["m"]) for r in rows)
P("G2  Thm 4.3 shape on all 972: all rotations", shape_rot, "; 2nd = -1st", shape_neg,
  "; 3rd = kappa(m)", shape_kap)
OUT["thm43_shape"] = [shape_rot, shape_neg, shape_kap]
prod_ok = all(len(pim[m]) == 9 and
              len({r["d27"][0][0] for r in rows if r["m"] == m}) == 9 and
              sum(1 for r in rows if r["m"] == m) == 81 for m in X18)
P("G2  complete product 9 x 9 per layer :", prod_ok)

idx_of = {(r["m"], r["d27"], r["pi"]): i for i, r in enumerate(rows)}
def label(i):
    if i is None: return "ROW-NOT-IN-CENSUS"
    if i in S09 and i in S12: return "UNDECIDABLE(both)"
    if i in S09: return "NN-09"
    if i in S12: return "NN-12"
    return "UNDECIDABLE(neither)"
raw_tab, k_tab = {}, {}
for i, r in enumerate(rows):
    if r["m"] not in mono: continue
    a = famB[r["pi"]]; d00 = r["d27"][0][0]; k = (5 * d00) % 9
    lab = "both" if (i in S09 and i in S12) else ("NN-09" if i in S09 else
          ("NN-12" if i in S12 else "neither"))
    raw_tab.setdefault((a % 3, d00 % 3), set()).add(lab)
    k_tab.setdefault((a % 3, k % 3), set()).add(lab)
P("G2  RAW table (a mod 3, d_00 mod 3) -> roster, over the %d monomial rows:"
  % sum(1 for r in rows if r["m"] in mono))
for key in sorted(raw_tab): P("       a=%d d00=%d :" % key, sorted(raw_tab[key]))
P("G2  k-normalised table (a mod 3, k=5d00 mod 3):")
for key in sorted(k_tab): P("       a=%d k=%d   :" % key, sorted(k_tab[key]))
raw_ok = (raw_tab[(1, 1)] == {"NN-09"} and raw_tab[(2, 2)] == {"NN-09"} and
          raw_tab[(1, 2)] == {"NN-12"} and raw_tab[(2, 1)] == {"NN-12"})
spec_ok = (k_tab[(1, 1)] == {"NN-12"} and k_tab[(2, 2)] == {"NN-12"} and
           k_tab[(1, 2)] == {"NN-09"} and k_tab[(2, 1)] == {"NN-09"})
P("G2  RAW rule  NN-09 <=> d_00 = +a (both != 0) :", raw_ok)
P("G2  spec 1.2 rule NN-12 <=> a = k (both != 0) :", spec_ok)
OUT["raw_table"] = {"a%dd%d" % k_: sorted(v) for k_, v in raw_tab.items()}
OUT["k_table"] = {"a%dk%d" % k_: sorted(v) for k_, v in k_tab.items()}
OUT["raw_rule_ok"], OUT["spec_rule_ok"] = raw_ok, spec_ok

# G2b  is the raw table also valid in the NON-monomial layers (where a is undefined)?
#      probe: does the roster membership depend on d_00 only through d_00 mod 3, per pi?
nonmono_dep = {}
for m in X18:
    if m in mono: continue
    bad = 0
    for pi in pim[m]:
        by3 = {}
        for d00 in range(9):
            i = idx_of.get((m, ((d00, 0), ((-d00) % 9, 0), (kappa(m), 0)), pi))
            by3.setdefault(d00 % 3, set()).add(label(i))
        if any(len(v) > 1 for v in by3.values()): bad += 1
    nonmono_dep[m] = bad
P("G2b non-monomial layers: #pi for which roster label is NOT a function of d_00 mod 3 :",
  nonmono_dep)
OUT["nonmono_label_depends_only_on_d00_mod3"] = {str(k): v for k, v in nonmono_dep.items()}

# ------------------------------------------------------------------ G3  dihedral window
P("")
r9 = SH
s9 = INVL
XD = r9
YD = mul(s9, r9)                        # MakeGn block 1:  y = s*r  (GAP order)
ZD = inv(mul(YD, XD))
D9 = {mul(pw(r9, a), pw(s9, e, 2)): (a, e) for a in range(9) for e in range(2)}
P("G3  Xbar_dih =", one(XD), " Ybar_dih =", one(YD), " z_dih =", one(ZD),
  " |D9| =", len(D9), " types", ctype(XD), ctype(YD), ctype(ZD))
mirD = [g for g in itertools.permutations(range(9))
        if conj(XD, g) == inv(XD) and conj(YD, g) == inv(YD)]
LDs = [g for g in itertools.permutations(range(9)) if conj(SH, g) == XD]
LDs2 = [g for g in LDs if conj(INVL, g) == mirD[0]]
LD = LDs2[0]
P("G3  mirror pin count =", len(mirD), " rho_mir_dih =", one(mirD[0]),
  " == Ybar_dih :", mirD[0] == YD)
P("G3  L_dih pins: (i)", len(LDs), " (i)+(ii)", len(LDs2), " L_dih =", one(LD),
  " = SH^", [b for b in range(9) if pw(SH, b) == LD])
P("G3  Y_geom_dih = L_dih Ybar_dih L_dih^-1 =", one(mul(mul(LD, YD), inv(LD))),
  " == INV :", mul(mul(LD, YD), inv(LD)) == INVL)
OUT["G3"] = {"Xd": one(XD), "Yd": one(YD), "Zd": one(ZD), "RMIRd": one(mirD[0]),
             "Ld": one(LD), "Ygeom_d_is_INV": mul(mul(LD, YD), inv(LD)) == INVL}

def rho_of(chi, e, Lmap):
    base = tuple((chi * j - e) % 9 for j in range(9))
    return mul(mul(inv(Lmap), base), Lmap)

def star_solve(chi, e, univ, Y, Lmap, reading="B", direction="dir1"):
    rho = rho_of(chi % 9, e, Lmap)
    rhs = conj(Y, rho) if direction == "dir1" else conj(Y, inv(rho))
    Ychi = pw(Y, chi % ordr(Y), ordr(Y))
    out = []
    for pi in univ:
        lhs = mul(mul(pi, Ychi), inv(pi)) if reading == "B" else mul(mul(inv(pi), Ychi), pi)
        if lhs == rhs: out.append(pi)
    return out

# closed form d_00(e) in every layer, and the DIR gate on the dihedral window
tabD, xgate1, xgate2 = {}, {}, {}
for m in X18:
    chi = 2 * m + 1
    row = {}
    for e in range(9):
        sols = star_solve(chi, e, D9, YD, LD)
        rots = [p for p in sols if D9[p][1] == 0]
        assert len(rots) == 1, (m, e, len(sols), len(rots))
        row[e] = D9[rots[0]][0]
    tabD[m] = [row[e] for e in range(9)]
    xgate1[m] = all(conj(XD, rho_of(chi % 9, e, LD)) == pw(XD, chi % 9) for e in range(9))
    xgate2[m] = all(conj(XD, inv(rho_of(chi % 9, e, LD))) == pw(XD, chi % 9) for e in range(9))
P("G3  d_00(e) per layer (reading B x dir1):")
for m in X18: P("       m=%2d chi=%d :" % (m, (2 * m + 1) % 9), tabD[m],
                " == identity:", tabD[m] == list(range(9)))
P("G3  DIR gate rho^-1 Xd rho == Xd^chi   dir1:", xgate1)
P("G3  DIR gate                            dir2:", xgate2)
OUT["d00_table"] = {str(m): tabD[m] for m in tabD}
OUT["dih_dir_gate"] = {"dir1": xgate1, "dir2": xgate2}
# the four reading x direction combinations at chi = 19
four = {}
for rdg in ("A", "B"):
    for dr in ("dir1", "dir2"):
        v = []
        for e in range(9):
            sols = star_solve(19, e, D9, YD, LD, reading=rdg, direction=dr)
            rots = [p for p in sols if D9[p][1] == 0]
            v.append(D9[rots[0]][0] if len(rots) == 1 else None)
        four[rdg + "_" + dr] = v
P("G3  chi=19: d_00(e) for the 4 combinations:", json.dumps(four))
OUT["four_combos_chi19"] = four

# ------------------------------------------------------------------ G4  three-prime run
P("")
def frac_mod(q, p): return (q.numerator % p) * pow(q.denominator % p, -1, p) % p
def z9list(p): return sorted(z for z in range(2, p) if pow(z, 9, p) == 1 and pow(z, 3, p) != 1)
def kum(q, p, z9):
    v = pow(frac_mod(q, p), (p - 1) // 9, p)
    for e in range(9):
        if pow(z9, e, p) == v: return e
    return None
C0 = Fr(-27, 2); CD = Fr(1, 128)

def build_and_lookup(m, d00, a):
    d27 = ((d00 % 9, 0), ((-d00) % 9, 0), (kappa(m), 0))
    pi = mul(pw(XB, a % 9), pw(YB, (-a) % 9))
    return idx_of.get((m % 18, d27, pi))

table = []
for p in (19, 37, 73):
    m = ((p - 1) // 2) % 18
    for z9 in z9list(p):
        e0 = kum(C0, p, z9); ed = kum(CD, p, z9); edn = kum(Fr(-1, 128), p, z9)
        # (star) solve on the PSL window -- do NOT assume a = e0, SOLVE for pi
        sols = star_solve(p, e0, PSL, YB, L)
        hits = [pi for pi in sols if pi in pim[m]]
        a_solved = famB[hits[0]] if (len(hits) == 1 and hits[0] in famB) else None
        # (star)_dih solve on the D_9 window -- SOLVE for d_00
        solsD = star_solve(p, ed, D9, YD, LD)
        rotsD = [x for x in solsD if D9[x][1] == 0]
        d00_solved = D9[rotsD[0]][0] if len(rotsD) == 1 else None
        i = build_and_lookup(m, d00_solved, a_solved)
        table.append({"p": p, "m": m, "z9": z9, "e0": e0, "e_dih": ed, "e_dih_negc": edn,
                      "a": a_solved, "d00": d00_solved, "k": (5 * d00_solved) % 9,
                      "star_sols": len(sols), "census_hits": len(hits),
                      "row": i, "in_symdiff": i in (S09 ^ S12), "SELECT": label(i)})
P("G4  three-prime run -- a and d_00 SOLVED (not assumed) from (star) and (star)_dih")
P("      p   m  z9   e0 edih   a d00   k  a%3 k%3 d00%3  #sol #hit   row  sd  SELECT")
for x in table:
    P("   %4d %3d %3d %4d %4d %3d %3d %3d %4d %3d %5d %5d %4d %5s %3s  %s" %
      (x["p"], x["m"], x["z9"], x["e0"], x["e_dih"], x["a"], x["d00"], x["k"],
       x["a"] % 3, x["k"] % 3, x["d00"] % 3, x["star_sols"], x["census_hits"],
       x["row"], x["in_symdiff"], x["SELECT"]))
sel = sorted({x["SELECT"] for x in table})
P("G4  SELECT over 18 cells =", sel,
  " ; e0 == e_dih mod 3 everywhere:", all(x["e0"] % 3 == x["e_dih"] % 3 for x in table),
  " ; mod 9:", all(x["e0"] == x["e_dih"] for x in table))
P("G4  c_dih sign variant gives same e_dih:", all(x["e_dih"] == x["e_dih_negc"] for x in table))
P("G4  discriminating (a,k both nonzero mod 3):",
  all(x["a"] % 3 and x["k"] % 3 for x in table))
OUT["run18"] = table
OUT["SELECT_18cells"] = sel

# ------------------------------------------------------------------ G5  controls
P("")
def pipeline(c0=C0, cdih=CD, epsB=1, epsD=1, ub=1, ud=1, Lb=None, Ld=None, primes=(19, 37, 73)):
    Lb = Lb or L; Ld = Ld or LD
    res = []
    for p in primes:
        m = ((p - 1) // 2) % 18
        for z9 in z9list(p):
            e0 = kum(c0, p, pow(z9, ub, p)); ed = kum(cdih, p, pow(z9, ud, p))
            if e0 is None or ed is None: res.append("NO-ROOT"); continue
            a = (epsB * e0) % 9; d00 = (epsD * ed) % 9
            res.append(label(build_and_lookup(m, d00, a)))
    return sorted(set(res))
base = pipeline()
P("G5  baseline :", base)
ctl = {}
def chk(name, got, exp):
    ok = set(got) <= set(exp if isinstance(exp, list) else [exp])
    ctl[name] = {"got": got, "expected": exp, "pass": bool(ok)}
    P("   %-32s -> %-26s %s" % (name, ",".join(got), "PASS" if ok else "**FAIL**"))
chk("eps_B flip", pipeline(epsB=-1), "NN-12")
chk("eps_D flip", pipeline(epsD=-1), "NN-12")
chk("both flip (CONT-7)", pipeline(epsB=-1, epsD=-1), "NN-09")
for u in (2, 4, 5, 7, 8):
    chk("zeta^%d both sides" % u, pipeline(ub=u, ud=u), "NN-09")
for u in (2, 4, 5, 7, 8):
    chk("zeta^%d Belyi only" % u, pipeline(ub=u), "NN-12" if u % 3 == 2 else "NN-09")
for u in (2, 4, 5, 7, 8):
    chk("zeta^%d dihedral only" % u, pipeline(ud=u), "NN-12" if u % 3 == 2 else "NN-09")
chk("c_dih -> 2^-8", pipeline(cdih=Fr(1, 256)), "NN-12")
chk("c_dih -> 2^-4", pipeline(cdih=Fr(1, 16)), "NN-09")
chk("c_dih -> -2^-7", pipeline(cdih=Fr(-1, 128)), "NN-09")
chk("c_dih -> 2^-7 * 3^9 (9th pw)", pipeline(cdih=Fr(3 ** 9, 128)), "NN-09")
chk("c_dih -> reciprocal 2^+7", pipeline(cdih=Fr(128, 1)), "NN-12")
chk("c0 -> -27 (cube)", pipeline(c0=Fr(-27, 1)),
    ["UNDECIDABLE(neither)", "UNDECIDABLE(both)"])
chk("c0 -> -54", pipeline(c0=Fr(-54, 1)), "NN-12")
chk("c0 -> spec 'u0' = -3^6 5^9/2^8", pipeline(c0=-Fr(3 ** 6 * 5 ** 9, 2 ** 8)), "NN-12")
chk("c0 -> TRUE u0 = -2^8/(3^6 5^9)", pipeline(c0=-Fr(2 ** 8, 3 ** 6 * 5 ** 9)), "NN-09")
chk("c0 -> reciprocal -2/27", pipeline(c0=Fr(-2, 27)), "NN-12")
OUT["controls"] = ctl
# DC-12 / DC-13
per_layer = {m: (sum(1 for i, r in enumerate(rows) if r["m"] == m and i in S09),
                 sum(1 for i, r in enumerate(rows) if r["m"] == m and i in S12)) for m in X18}
P("G5  DC-12 per-layer (NN09,NN12) counts identical :",
  all(a == b for a, b in per_layer.values()), sorted(set(per_layer.values())))
i_cc = build_and_lookup(17, 0, 0)
P("G5  DC-13 complex conjugation (m=17,a=0,d00=0) -> row", i_cc, label(i_cc))
OUT["DC12"] = all(a == b for a, b in per_layer.values())
OUT["DC13"] = [i_cc, label(i_cc)]

# ------------------------------------------------------------------ G6  p = 7
P("")
p, k = 7, 9
f = [3] + [0] * 8 + [1]                       # X^9 + 3 over F_7
def fmulmod(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        if u:
            for j, v in enumerate(b): r[i + j] = (r[i + j] + u * v) % p
    while len(r) >= len(f):
        c = r[-1]
        if c:
            sh = len(r) - len(f)
            for i in range(len(f)): r[sh + i] = (r[sh + i] - c * f[i]) % p
        r.pop()
    return r + [0] * (k - len(r))
ONE = [1] + [0] * 8
def fpow(a, e):
    acc, b = list(ONE), list(a)
    while e:
        if e & 1: acc = fmulmod(acc, b)
        b = fmulmod(b, b); e >>= 1
    return acc
GAM = [0, 1] + [0] * 7
irred = fpow(GAM, p ** k) == GAM and all(fpow(GAM, p ** d) != GAM for d in range(1, k) if k % d == 0)
P("G6  F_7^9 = F_7[X]/(X^9+3) irreducible :", irred, " ; gamma = X, gamma^9 =",
  fpow(GAM, 9), " ; c0 mod 7 =", frac_mod(C0, 7), " c_dih mod 7 =", frac_mod(CD, 7))
Z9 = fpow(GAM, 3)
P("G6  zeta_9bar := gamma^3 =", Z9, " order-9 check:", fpow(Z9, 9) == ONE and fpow(Z9, 3) != ONE)
val = fpow(GAM, p - 1)
e7 = next(e for e in range(9) if fpow(Z9, e) == val)
P("G6  zeta_9bar^e = gamma^(p-1)  =>  e0 = e_dih =", e7, " (c0 == c_dih mod 7 forces this)")
m7, chi7 = 3, 7
sols7 = star_solve(chi7, e7, PSL, YB, L)
hits7 = [pi for pi in sols7 if pi in pim[m7]]
solsD7 = star_solve(chi7, e7, D9, YD, LD)
rots7 = [x for x in solsD7 if D9[x][1] == 0]
d007 = D9[rots7[0]][0]
i7 = idx_of.get((m7, ((d007, 0), ((-d007) % 9, 0), (kappa(m7), 0)), hits7[0])) if len(hits7) == 1 else None
P("G6  p=7 : (star) sols", len(sols7), " census hits", len(hits7), " pi =", one(hits7[0]),
  " ; d_00 =", d007, " ; row", i7, "->", label(i7), " in symdiff:", i7 in (S09 ^ S12))
P("G6  pi is monomial (in famB)?", hits7[0] in famB)
OUT["p7"] = {"e": e7, "d00": d007, "row": i7, "select": label(i7),
             "pi": one(hits7[0]), "monomial": hits7[0] in famB, "irreducible": irred}

# ------------------------------------------------------------------ G7  vacuity probes
P("")
# (i) how much of the 972-row census would a WRONG d_00 still land in?
cnt = {}
for dd in range(9):
    i = build_and_lookup(9, dd, 1)
    cnt[dd] = label(i)
P("G7  at m=9, a=1 : SELECT as a function of d_00 =", cnt)
# (ii) same for a
cnt2 = {aa: label(build_and_lookup(9, 1, aa)) for aa in range(9)}
P("G7  at m=9, d_00=1 : SELECT as a function of a =", cnt2)
# (iii) is the rotation pin needed, or does census membership already force it?
bad = 0
for e in range(9):
    solsD = star_solve(19, e, D9, YD, LD)
    for x in solsD:
        aa, ee = D9[x]
        if ee == 1:
            i = idx_of.get((9, ((aa, 0), ((-aa) % 9, 0), (kappa(9), 0)), mul(pw(XB, e), pw(YB, -e))))
            # the reflection solution has D9 coords (aa,1) -> no census row has e=1
            bad += 1
P("G7  reflection solutions of (star)_dih exist (%d over e=0..8) but have D9 e-coord 1," % bad)
P("     and NO census row has a reflection component (all_rotations =", shape_rot,
  ") => census membership ALONE forces the rotation; Thm 4.3 is not load-bearing here.")
OUT["G7"] = {"select_vs_d00": cnt, "select_vs_a": cnt2, "reflection_solutions": bad}

with open(os.path.join(ROOT, "scratchpad", "fal_c3_sel_out.json"), "w", encoding="utf-8") as fh:
    json.dump(OUT, fh, indent=1, sort_keys=True, ensure_ascii=False, default=str)
P("\nwrote fal_c3_sel_out.json")
