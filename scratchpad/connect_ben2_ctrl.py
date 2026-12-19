#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONNECT ben2 -- destructive controls (spec v1.2 sec.5.4', ruling 1814).

Every control re-runs the SAME pipeline as connect_ben2_run.py with exactly one
input perturbed, and reports whether SELECT moves in the pre-registered direction.
"""

import json, os, sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import connect_ben1_conv as C

OUT = {}
def say(*a):
    print(*a)

rows = C.load_census_rows()
with open(C.rpath("search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json"),
          encoding="utf-8") as fh:
    rec = json.load(fh)
cands = {c["candidate_id"]: c for c in rec["finite_index3_census"]["nonnormal_candidates"]}
NN09 = set(cands["IDX3-NN-09"]["row_indices"])
NN12 = set(cands["IDX3-NN-12"]["row_indices"])
idx_of = {}
for i, rw in enumerate(rows):
    idx_of[(rw["m"], tuple(tuple(x) for x in rw["d27"]), rw["pi"])] = i

def kappa(m):
    return ((m + 1) if (m % 2 == 1) else (-m)) % 9

def frac_mod(q, p):
    return (q.numerator % p) * pow(q.denominator % p, -1, p) % p

def zeta9s(p):
    return sorted(z for z in range(2, p) if pow(z, 9, p) == 1 and pow(z, 3, p) != 1)

def dlog9(v, z9, p):
    for e in range(9):
        if pow(z9, e, p) == v:
            return e
    return None

def kummer(q, p, z9):
    return dlog9(pow(frac_mod(q, p), (p - 1) // 9, p), z9, p)

def lookup(m, d00, a):
    d27 = ((d00 % 9, 0), ((-d00) % 9, 0), (kappa(m), 0))
    pi = C.prod(C.pw(C.XBAR, a % 9), C.pw(C.YBAR, -a % 9))
    i = idx_of.get((m % 18, d27, pi))
    if i is None:
        return None, "ROW-NOT-IN-CENSUS"
    if i in NN09 and i in NN12:
        return i, "UNDECIDABLE(both)"
    if i in NN09:
        return i, "NN-09"
    if i in NN12:
        return i, "NN-12"
    return i, "UNDECIDABLE(neither)"

C0 = F(-27, 2)
CDIH = F(1, 128)
PRIMES = [19, 37, 73]

def pipeline(c0=C0, cdih=CDIH, eps_B=1, eps_D_flip=1, z9_shift_belyi=1, z9_shift_dih=1,
             half=True):
    """returns the multiset of SELECT verdicts over 3 primes x 6 zeta_9bar."""
    out = []
    for p in PRIMES:
        m = ((p - 1) // 2) % 18
        for z9 in zeta9s(p):
            zb = pow(z9, z9_shift_belyi, p)
            zd = pow(z9, z9_shift_dih, p)
            e0 = kummer(c0, p, zb)
            ed = kummer(cdih, p, zd)
            if e0 is None or ed is None:
                out.append("NO-ROOT")
                continue
            a = (eps_B * e0) % 9
            d00 = (eps_D_flip * ed) % 9
            out.append(lookup(m, d00, a)[1])
    return out

def verdict(name, res, expect, note=""):
    """expect = a string (exact single value) or a list (the result must be a subset)."""
    s = sorted(set(res))
    ok = (set(s) <= set(expect)) if isinstance(expect, list) else (s == [expect])
    say("   %-34s -> %-24s %s   %s" % (name, ",".join(s), "PASS" if ok else "**FAIL**", note))
    return {"result": s, "expected": expect, "pass": bool(ok), "note": note}

base = pipeline()
say("CTRL baseline (unperturbed) :", sorted(set(base)))
OUT["baseline"] = sorted(set(base))
assert sorted(set(base)) == ["NN-09"]

say("")
say("CTRL destructive controls (spec sec.5.4' + ruling 1814 dispatch):")
res = {}
res["DC-10prime_eps_B_flip"] = verdict(
    "DC-10' eps_B -> -eps_B", pipeline(eps_B=-1), "NN-12",
    "SELECT must swap (a is live in the implementation)")
res["eps_D_flip"] = verdict(
    "eps_D -> -eps_D", pipeline(eps_D_flip=-1), "NN-12",
    "SELECT must swap (k is live)")
res["CONT7_both_sides_flip"] = verdict(
    "both signs flipped", pipeline(eps_B=-1, eps_D_flip=-1), "NN-09",
    "SELECT must be INVARIANT (sec.4.3: only the relative sign matters)")
for u in (2, 4, 5, 7, 8):
    res["DC-11prime_u%d" % u] = verdict(
        "DC-11' zeta^%d both sides" % u, pipeline(z9_shift_belyi=u, z9_shift_dih=u),
        "NN-09", "CONT-1: invariant")
for u in (2, 4, 5, 7, 8):
    exp = "NN-12" if u % 3 == 2 else "NN-09"
    res["DC-11pp_u%d" % u] = verdict(
        "DC-11\" zeta^%d Belyi only" % u, pipeline(z9_shift_belyi=u),
        exp, "flips iff u = 2 mod 3 (u^-1 mod 3)")
res["u_dih_sensitivity_2m8"] = verdict(
    "u_dih 2^-7 -> 2^-8", pipeline(cdih=F(1, 256)), "NN-12",
    "the recorded local3 sensitivity: [2^-8]_3 = [2] != [2]^2")
res["u_dih_same_class_2m4"] = verdict(
    "u_dih 2^-7 -> 2^-4", pipeline(cdih=F(1, 16)), "NN-09",
    "same cube class -> no-op (guards against a spurious 'any change flips')")
res["u_dih_sign"] = verdict(
    "u_dih -> -2^-7", pipeline(cdih=F(-1, 128)), "NN-09",
    "sign is a 9th power -> invariant")
res["DC-17_fake_c0_cube"] = verdict(
    "DC-17 c0 -> -27 (a cube)", pipeline(c0=F(-27, 1)),
    ["UNDECIDABLE(neither)", "UNDECIDABLE(both)"],
    "a = 0 mod 3 -> undecidable, as pre-registered")
res["DC-17_fake_c0_inverse_class"] = verdict(
    "DC-17 c0 -> -27*2 = [2]^1", pipeline(c0=F(-54, 1)), "NN-12",
    "inverse cube class -> SELECT flips")
u0_spec = F(-3 ** 6 * 5 ** 9, 2 ** 8)
res["DC-20_u0_trap"] = verdict(
    "DC-20 c0 -> u0 (spec sec.2.2)", pipeline(c0=u0_spec), "NN-12",
    "the frozen spec sec.2.2 value of 'u0'")
OUT["controls"] = res

# --------------------------------------------------------------- DC-12 / DC-13
say("")
m_only = {}
for m in sorted({rw["m"] for rw in rows}):
    n09 = sum(1 for i, rw in enumerate(rows) if rw["m"] == m and i in NN09)
    n12 = sum(1 for i, rw in enumerate(rows) if rw["m"] == m and i in NN12)
    m_only[m] = (n09, n12)
dc12 = all(v[0] == v[1] for v in m_only.values())
say("CTRL DC-12  m coordinate alone: identical per-layer counts in both rosters :", dc12,
    " (each layer:", sorted(set(m_only.values())), ")")
OUT["DC-12"] = {"pass": dc12, "per_layer_counts": {str(k): list(v) for k, v in m_only.items()}}

i_cc, sel_cc = lookup(17, 0, 0)
say("CTRL DC-13  sigma = complex conjugation (m=17, a=0, k=0) -> row", i_cc, ":", sel_cc,
    " in cap :", i_cc in (NN09 & NN12))
OUT["DC-13"] = {"row": i_cc, "verdict": sel_cc, "in_intersection": i_cc in (NN09 & NN12)}

# ---------------------------------------- DC-14' : a chi != +-1 prime, real arithmetic
say("")
def dc14prime(p, k, f):
    """F_{p^k} = F_p[X]/(f); f given (ben1 used X^9 + 3 over F_7). Irreducibility verified."""
    def pm(a, b):
        r = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    r[i + j] = (r[i + j] + x * y) % p
        return r
    def pmod(a):
        a = list(a)
        while len(a) >= len(f):
            c = a[-1]
            if c:
                sh = len(a) - len(f)
                for i in range(len(f)):
                    a[sh + i] = (a[sh + i] - c * f[i]) % p
            a.pop()
        return a + [0] * (len(f) - 1 - len(a))
    one = [1] + [0] * (k - 1)
    X = pmod([0, 1])
    def mul(a, b):
        return pmod(pm(a, b))
    def powe(a, e):
        acc, b = list(one), list(a)
        while e:
            if e & 1:
                acc = mul(acc, b)
            b = mul(b, b)
            e >>= 1
        return acc
    # irreducibility: X^(p^k) = X and X^(p^d) != X for every proper divisor d of k
    def frob(e):
        cur = list(X)
        for _ in range(e):
            cur = powe(cur, p)
        return cur
    irred = (frob(k) == X) and all(frob(d) != X for d in range(1, k) if k % d == 0)
    q = p ** k
    z9 = None
    import random
    rnd = random.Random(20260830)
    while z9 is None:
        el = [rnd.randrange(p) for _ in range(k)]
        if all(x == 0 for x in el):
            continue
        cand = powe(el, (q - 1) // 9)
        if powe(cand, 3) != one and powe(cand, 9) == one:
            z9 = cand
    def emb(fr):
        return [frac_mod(fr, p)] + [0] * (k - 1)
    # spec sec.5.5 step 3 / [G-C9](e): fix a root gamma of T^9 - c0 and READ
    #     zeta_9bar^{e} = gamma^{p-1}       (Frobenius acts as x -> x^p)
    # For f = X^9 + 3 over F_7 the class X is such a root: X^9 = -3 = 4 = c0 = c_dih mod 7.
    gam = X
    gam_ok0 = (powe(gam, 9) == emb(C0))
    gam_okd = (powe(gam, 9) == emb(CDIH))
    def kum_root(gamma):
        val = powe(gamma, p - 1)
        for e in range(9):
            if powe(z9, e) == val:
                return e
        return None
    e0 = kum_root(gam) if gam_ok0 else None
    ed = kum_root(gam) if gam_okd else None
    return {"p": p, "k": k, "field": "F_%d^%d" % (p, k), "min_poly_coeffs_asc": f,
            "irreducible": irred, "chi_mod9": p % 9, "m": ((p - 1) // 2) % 18,
            "zeta9bar_poly": z9, "zeta9bar_is_gamma_cubed": z9 == powe(gam, 3),
            "gamma_ninth_power_is_c0": gam_ok0, "gamma_ninth_power_is_c_dih": gam_okd,
            "c0_mod_p": frac_mod(C0, p), "c_dih_mod_p": frac_mod(CDIH, p),
            "reading": "zeta_9bar^e = gamma^(p-1)",
            "e0": e0, "e_dih": ed}

d14 = dc14prime(7, 9, [3] + [0] * 8 + [1])
say("CTRL DC-14' chi != +-1 control prime p=7 (chi=7, m=3), field", d14["field"],
    " min poly (asc)", d14["min_poly_coeffs_asc"], " irreducible :", d14["irreducible"])
say("     c0 = c_dih =", d14["c0_mod_p"], "mod 7 ; gamma = X with gamma^9 = c0 :",
    d14["gamma_ninth_power_is_c0"], "and = c_dih :", d14["gamma_ninth_power_is_c_dih"])
say("     zeta_9bar = gamma^3 :", d14["zeta9bar_is_gamma_cubed"],
    "  reading", d14["reading"], " ->  e0 =", d14["e0"], "  e_dih =", d14["e_dih"])
OUT["DC-14prime_root_prime_P"] = d14
OUT["DC-14prime_e0_edih_mod3"] = (d14["e0"] - d14["e_dih"]) % 3 == 0

# ---- full end-to-end pipeline at p = 7 : chi = 7 (NOT +-1), NON-monomial layer m = 3
PSL = set()
frontier = [C.ID]
while frontier:
    g = frontier.pop()
    if g in PSL:
        continue
    PSL.add(g)
    frontier.append(C.gap(g, C.XBAR))
    frontier.append(C.gap(g, C.YBAR))
pim7 = {rw["pi"] for rw in rows if rw["m"] == 3}
chi7, m7, e07, ed7 = 7, 3, d14["e0"], d14["e_dih"]
base7 = tuple((chi7 * j - e07) % 9 for j in range(9))
rho7 = C.prod(C.inv(C.L), base7, C.L)
rhs7 = C.cj(C.YBAR, rho7)
sol7 = [pi for pi in PSL if C.prod(pi, C.pw(C.YBAR, chi7), C.inv(pi)) == rhs7]
hit7 = [pi for pi in sol7 if pi in pim7]
say("     |PSL| =", len(PSL), " (star) solutions =", len(sol7), " census hits =", len(hit7),
    " pi =", C.zero2one(hit7[0]) if len(hit7) == 1 else None)
d00_7 = ed7                                        # [CONN-DIH] : d_00 = e_dih in every layer
d27_7 = ((d00_7 % 9, 0), ((-d00_7) % 9, 0), (kappa(m7), 0))
i7 = idx_of.get((m7, d27_7, hit7[0])) if len(hit7) == 1 else None
sel7 = (("NN-09" if i7 in NN09 else "") + ("NN-12" if i7 in NN12 else "")) if i7 is not None else None
sel7 = sel7 or "UNDECIDABLE(neither)"
if i7 in NN09 and i7 in NN12:
    sel7 = "UNDECIDABLE(both)"
say("CTRL DC-14' FULL PIPELINE p=7 : m=3, e0=%s, e_dih=%s, d_00=%s, row=%s -> %s"
    % (e07, ed7, d00_7, i7, sel7), " in symdiff :", (i7 in (NN09 ^ NN12)))
OUT["DC-14prime_full_pipeline_p7"] = {
    "p": 7, "chi": 7, "m": 3, "monomial_layer": False, "e0": e07, "e_dih": ed7,
    "d00": d00_7, "pi_1based": C.zero2one(hit7[0]) if len(hit7) == 1 else None,
    "star_solutions": len(sol7), "census_hits": len(hit7),
    "row_index": i7, "SELECT": sel7, "in_symdiff": bool(i7 in (NN09 ^ NN12)),
    "agrees_with_baseline": sel7 == "NN-09"}

# ---- how much of the L pin does the p=7 agreement actually test?
r_ = C.SH
s_ = C.INVL
XD, YD = r_, C.gap(s_, r_)
D9set = {C.gap(C.pw(r_, a), C.pw(s_, e)) for a in range(9) for e in range(2)}
def d9a(pp):
    for a in range(9):
        if pp == C.pw(r_, a):
            return a
    return None

grid = {}
for bd in range(9):                              # L_dih -> SH^bd
    Ld = C.pw(C.SH, bd)
    based = tuple((7 * j - ed7) % 9 for j in range(9))
    rhod = C.prod(C.inv(Ld), based, Ld)
    rhsd = C.cj(YD, rhod)
    rots = [pp for pp in D9set if d9a(pp) is not None
            and C.prod(pp, YD, C.inv(pp)) == rhsd]
    assert len(rots) == 1
    d00b = d9a(rots[0])
    for bb in range(9):                          # L_belyi -> SH^bb  (composed as L o SH^bb)
        Lb = C.gap(C.pw(C.SH, bb), C.L)
        baseb = tuple((7 * j - e07) % 9 for j in range(9))
        rhob = C.prod(C.inv(Lb), baseb, Lb)
        rhsb = C.cj(C.YBAR, rhob)
        hits = [pi for pi in PSL
                if C.prod(pi, C.pw(C.YBAR, 7), C.inv(pi)) == rhsb and pi in pim7]
        if len(hits) != 1:
            grid[(bd, bb)] = "no-unique-hit"
            continue
        d27b = ((d00b % 9, 0), ((-d00b) % 9, 0), (kappa(3), 0))
        ii = idx_of.get((3, d27b, hits[0]))
        grid[(bd, bb)] = ("NN-09" if ii in NN09 else ("NN-12" if ii in NN12 else "other")) \
            if ii is not None else "no-row"
n09 = sum(1 for v in grid.values() if v == "NN-09")
say("CTRL L-shift sensitivity at p=7 (chi=7): over the 81 (L_dih, L_Belyi) shift pairs,")
say("     NN-09 in %d/81, NN-12 in %d/81, other in %d/81 ; pinned pair (SH^5, L) gives %s"
    % (n09, sum(1 for v in grid.values() if v == "NN-12"),
       sum(1 for v in grid.values() if v not in ("NN-09", "NN-12")), grid[(5, 0)]))
say("     REASON (not luck): L -> L o SH^b moves the Kummer index by b(1-chi) mod 9;")
say("     chi = 7 gives 1-chi = -6 = 3 mod 9, so the shift is always a multiple of 3 and is")
say("     INVISIBLE mod 3. The same holds at chi = 1. All four primes used (7,19,37,73) have")
say("     chi = 1 mod 3, so the label pin T-2/L is NOT load-bearing for SELECT here.")
shifts = {}
for m in [0, 2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17]:
    chi = (2 * m + 1) % 9
    shifts[m] = sorted({(b * (1 - chi)) % 9 % 3 for b in range(9)})
say("     per-layer set of achievable shifts of e mod 3 :", shifts)
OUT["L_shift_sensitivity_p7"] = {
    "NN-09": n09, "NN-12": sum(1 for v in grid.values() if v == "NN-12"),
    "other": sum(1 for v in grid.values() if v not in ("NN-09", "NN-12")),
    "pinned_pair_verdict": grid[(5, 0)],
    "reason": "L -> L o SH^b shifts e by b(1-chi) mod 9; for chi = 1 mod 3 this is 0 mod 3",
    "achievable_e_shifts_mod3_per_layer": {str(k): v for k, v in shifts.items()},
    "grid": {"%d,%d" % k: v for k, v in grid.items()}}

# ------- T-1 / T-3 are refuted-if-flipped by the EXISTENCE of the row (no archaeology)
say("")
mono_hits = {}
for m in (0, 9):
    chi = 2 * m + 1
    for reading in ("A", "B"):
        for direction in ("dir1", "dir2"):
            h = []
            for e in range(9):
                base = tuple((chi * j - e) % 9 for j in range(9))
                rho = C.prod(C.inv(C.L), base, C.L)
                rhs = C.cj(C.YBAR, rho) if direction == "dir1" else C.cj(C.YBAR, C.inv(rho))
                sol = [pi for pi in PSL
                       if (C.prod(pi, C.pw(C.YBAR, chi), C.inv(pi)) if reading == "B"
                           else C.prod(C.inv(pi), C.pw(C.YBAR, chi), pi)) == rhs]
                h.append(len([p for p in sol if p in {rw["pi"] for rw in rows
                                                      if rw["m"] == m}]))
            mono_hits["m%d_%s_%s" % (m, reading, direction)] = h
say("CTRL T-1/T-3 existence argument: census hits per e_0 in the measurement layers")
for k in sorted(mono_hits):
    say("     %-14s" % k, mono_hits[k])
existence_ok = all(mono_hits["m%d_A_%s" % (m, d)][1:] == [0] * 8
                   for m in (0, 9) for d in ("dir1", "dir2")) and \
               all(mono_hits["m%d_B_%s" % (m, d)] == [1] * 9
                   for m in (0, 9) for d in ("dir1", "dir2"))
say("     => reading A yields NO row for e_0 != 0 under EITHER direction;",
    "reading B yields exactly one. PASS :", existence_ok)
say("     The arithmetic shadow of Frob_p IS a census row and e_0 != 0 was measured,")
say("     so reading A (equivalently a global f <-> f^-1 flip = T-3) is REFUTED without")
say("     appealing to the producer-code archaeology of spec sec.3.8.")
OUT["T1_T3_existence_argument"] = {"hits": mono_hits, "pass": bool(existence_ok),
  "statement": ("reading A gives 0 census hits for every e_0 != 0 in both measurement "
                "layers and under both directions; reading B gives exactly 1. Since the "
                "shadow of Frob_p is a census row and e_0 was measured nonzero, reading B "
                "is forced. SELECT therefore does not rest on spec sec.3.8's verbatim "
                "producer-code archaeology.")}

# ------------------------------------------------------- CC-14 : the u0 frame ledger
say("")
u0_inv_cert = F(-1423828125, 256)
u0_true = 1 / u0_inv_cert
ratio = C0 / u0_true
is9 = None
for cand in [F(15, 2), F(-15, 2)]:
    if cand ** 9 == ratio:
        is9 = cand
say("CC-14  ds4 cert field `input_u0_inverse` =", u0_inv_cert,
    " = -3^6*5^9/2^8  (the value spec sec.2.2 records as 'u0')")
say("CC-14  hence u0 = 1/that =", u0_true, "  and c0/u0 =", ratio, " = (", is9, ")^9 :",
    is9 is not None)
say("CC-14  => [c0]_9 == [u0]_9 EXACTLY; spec sec.4.4's '[c0]_3 = [u0]_3^-1' is inverted.")
OUT["CC-14"] = {"cert_field_input_u0_inverse": str(u0_inv_cert),
                "u0_reciprocal": str(u0_true), "c0_over_u0": str(ratio),
                "is_ninth_power_of": str(is9), "c0_and_u0_same_9th_power_class": is9 is not None}

with open(os.path.join(HERE, "connect_ben2_ctrl_out.json"), "w", encoding="utf-8") as fh:
    json.dump(OUT, fh, indent=1, sort_keys=True, ensure_ascii=False)
say("\nwrote connect_ben2_ctrl_out.json")
