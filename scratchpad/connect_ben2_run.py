#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONNECT ben2 -- the 3-prime run and the SELECT decision (ruling 1814).

Spec: scratchpad/connect_spec_v1.md v1.2 sec.1.2 / sec.3.6' / sec.5.
Conventions: imported from scratchpad/connect_ben1_conv.py (single point of truth).
eps_B = +1 and c0 = -27/2 are frozen ben1 results (cert 8d5f9d1da8f485e0).
d_00 = e_dih is the ben2 [CONN-DIH] result (connect_ben2_dih_out.json).

R1  census structural gates (Thm 4.3 shape, complete product, kappa table)
R2  the SELECT lookup rule re-derived from the two frozen 324-key rosters
R3  the 3-prime run  p = 19, 37, 73  x  6 choices of zeta_9bar
R4  SELECT
"""

import json, os, sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import connect_ben1_conv as C

OUT = {}
def say(*a):
    print(*a)

r = C.SH
sref = C.INVL
XD, YD = r, C.gap(sref, r)

# ------------------------------------------------------------------ inputs
rows = C.load_census_rows()                     # [{m, d27, pi, word}] x 972
with open(C.rpath("search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json"),
          encoding="utf-8") as fh:
    rec = json.load(fh)
cands = {c["candidate_id"]: c for c in rec["finite_index3_census"]["nonnormal_candidates"]}
NN09 = set(cands["IDX3-NN-09"]["row_indices"])
NN12 = set(cands["IDX3-NN-12"]["row_indices"])
say("R0  rows =", len(rows), " |NN-09| =", len(NN09), " |NN-12| =", len(NN12),
    " |cap| =", len(NN09 & NN12), " |symdiff| =", len(NN09 ^ NN12),
    " index range =", min(NN09 | NN12), "..", max(NN09 | NN12))
OUT["roster_sizes"] = {"rows": len(rows), "NN09": len(NN09), "NN12": len(NN12),
                       "cap": len(NN09 & NN12), "symdiff": len(NN09 ^ NN12),
                       "index_min": min(NN09 | NN12), "index_max": max(NN09 | NN12)}
OUT["roster_sha256_prefix"] = {"NN09": cands["IDX3-NN-09"]["row_indices_sha256"],
                               "NN12": cands["IDX3-NN-12"]["row_indices_sha256"],
                               "NN09_keys": cands["IDX3-NN-09"]["canonical_keys_sha256"],
                               "NN12_keys": cands["IDX3-NN-12"]["canonical_keys_sha256"]}

# ------------------------------------------------------------------ R1
def kappa(m):
    return ((m + 1) if (m % 2 == 1) else (-m)) % 9

def kappa_int(m):
    return (m + 1) if (m % 2 == 1) else (-m)

X18 = sorted({rw["m"] for rw in rows})
say("R1  X_18 =", X18)
kap_ok = all(kappa_int(m) % 2 == 0 for m in X18)
say("R1  D-13 canary: kappa(m) even for every m in X_18 :", kap_ok,
    {m: kappa_int(m) for m in X18})
OUT["X18"] = X18
OUT["kappa_even_canary"] = kap_ok
OUT["kappa_table_mod9"] = {str(m): kappa(m) for m in X18}

shape = {"all_rotations": True, "second_is_minus_first": True, "third_is_kappa": True}
for rw in rows:
    d = rw["d27"]
    if any(x[1] != 0 for x in d):
        shape["all_rotations"] = False
    if (d[0][0] + d[1][0]) % 9 != 0:
        shape["second_is_minus_first"] = False
    if d[2][0] != kappa(rw["m"]):
        shape["third_is_kappa"] = False
say("R1  Thm 4.3 shape on all 972 rows (r^{2k}, r^{-2k}, r^{kappa(m)}) :", shape)
OUT["thm43_shape_on_972"] = shape

pim = C.pi_by_layer(rows)
d00s = {}
for rw in rows:
    d00s.setdefault(rw["m"], set()).add(rw["d27"][0][0])
prod_ok = all(len(pim[m]) == 9 and len(d00s[m]) == 9 for m in X18)
cnt_ok = all(sum(1 for rw in rows if rw["m"] == m) == 81 for m in X18)
say("R1  complete product per layer (9 pi x 9 d00 = 81) :", prod_ok and cnt_ok)
OUT["complete_product"] = prod_ok and cnt_ok

famB = {C.prod(C.pw(C.XBAR, a), C.pw(C.YBAR, -a)): a for a in range(9)}
mono = [m for m in X18 if pim[m] == set(famB)]
say("R1  monomial layers (pi_m = {Xbar^a Ybar^-a}) :", mono)
OUT["monomial_layers"] = mono

# ------------------------------------------------------------------ R2
idx_of = {}
for i, rw in enumerate(rows):
    idx_of[(rw["m"], tuple(tuple(x) for x in rw["d27"]), rw["pi"])] = i

rule = {}
viol = 0
for i, rw in enumerate(rows):
    if rw["m"] not in mono:
        continue
    a = famB[rw["pi"]]
    k = (5 * rw["d27"][0][0]) % 9
    lab = ("NN-09" if i in NN09 else "") + ("NN-12" if i in NN12 else "")
    lab = lab if lab else "neither"
    if i in NN09 and i in NN12:
        lab = "both"
    key = (a % 3, k % 3)
    rule.setdefault(key, set()).add(lab)
say("R2  (a mod 3, k mod 3) -> roster membership, over the 4 monomial layers:")
for key in sorted(rule):
    say("      a=%d k=%d :" % key, sorted(rule[key]))
OUT["select_rule_table"] = {"a%d_k%d" % k: sorted(v) for k, v in rule.items()}
rule_ok = (rule[(1, 1)] == {"NN-12"} and rule[(2, 2)] == {"NN-12"} and
           rule[(1, 2)] == {"NN-09"} and rule[(2, 1)] == {"NN-09"} and
           rule[(0, 0)] == {"both"} and
           all(rule[k] == {"neither"} for k in rule if 0 in k and k != (0, 0)))
say("R2  spec sec.1.2 rule  (NN-12 <=> a = k != 0 ; NN-09 <=> a = -k != 0 ;",
    "otherwise no discrimination) reproduced :", rule_ok)
say("R2      rows covered by the table =", sum(1 for rw in rows if rw["m"] in mono))
OUT["select_rule_reproduced"] = rule_ok
OUT["select_rule_rows_covered"] = sum(1 for rw in rows if rw["m"] in mono)

# ---- the same rule in RAW key coordinates: no k-normalisation convention at all
raw = {}
for i, rw in enumerate(rows):
    if rw["m"] not in mono:
        continue
    a = famB[rw["pi"]]
    d00 = rw["d27"][0][0]
    lab = "both" if (i in NN09 and i in NN12) else (
        "NN-09" if i in NN09 else ("NN-12" if i in NN12 else "neither"))
    raw.setdefault((a % 3, d00 % 3), set()).add(lab)
say("R2  RAW form (no k normalisation): (a mod 3, d_00 mod 3) -> roster")
for key in sorted(raw):
    say("      a=%d d00=%d :" % key, sorted(raw[key]))
raw_ok = (raw[(1, 1)] == {"NN-09"} and raw[(2, 2)] == {"NN-09"} and
          raw[(1, 2)] == {"NN-12"} and raw[(2, 1)] == {"NN-12"})
say("R2  RAW rule:  NN-09 <=> d_00 = +a != 0 ;  NN-12 <=> d_00 = -a != 0   :", raw_ok)
OUT["select_rule_raw_table"] = {"a%d_d00%d" % k: sorted(v) for k, v in raw.items()}
OUT["select_rule_raw"] = ("NN-09 <=> d_00 = +a (mod 3, both nonzero) ; "
                          "NN-12 <=> d_00 = -a. This form uses only the two raw census key "
                          "coordinates (27-block first r-exponent, 9-block famB exponent) "
                          "and is free of the k = 5 d_00 normalisation.")
OUT["select_rule_raw_reproduced"] = raw_ok

# ------------------------------------------------------------------ R3
C0 = F(-27, 2)                     # ben1 exact  (phi / s^9)(P_0)
CDIH = F(1, 128)                   # ben2 exact  (phi_dih / s^9)(P_0)   [D1]
CDIH_NEG = F(-1, 128)

def frac_mod(q, p):
    return (q.numerator % p) * pow(q.denominator % p, -1, p) % p

def zeta9_candidates(p):
    assert (p - 1) % 9 == 0
    out = []
    for g in range(2, p):
        if pow(g, (p - 1) // 9, p) != 1 and pow(g, (p - 1) // 3, p) != 1:
            pass
    for z in range(2, p):
        if pow(z, 9, p) == 1 and pow(z, 3, p) != 1 and z != 1:
            out.append(z)
    return sorted(out)

def dlog9(val, z9, p):
    for e in range(9):
        if pow(z9, e, p) == val:
            return e
    return None

def kummer(q, p, z9):
    return dlog9(pow(frac_mod(q, p), (p - 1) // 9, p), z9, p)

def build_row(m, d00, a):
    d27 = ((d00 % 9, 0), ((-d00) % 9, 0), (kappa(m), 0))
    pi = C.prod(C.pw(C.XBAR, a), C.pw(C.YBAR, -a))
    return (m % 18, d27, pi)

def lookup(row):
    i = idx_of.get(row)
    if i is None:
        return None, "ROW-NOT-IN-CENSUS"
    if i in NN09 and i in NN12:
        return i, "UNDECIDABLE(in both)"
    if i in NN09:
        return i, "NN-09"
    if i in NN12:
        return i, "NN-12"
    return i, "UNDECIDABLE(in neither)"

PRIMES = [19, 37, 73]
EPS_B = +1                                   # ben1, frozen
run = []
for p in PRIMES:
    m = ((p - 1) // 2) % 18
    chi = p
    z9s = zeta9_candidates(p)
    for z9 in z9s:
        e0 = kummer(C0, p, z9)
        ed = kummer(CDIH, p, z9)
        ed_neg = kummer(CDIH_NEG, p, z9)
        a = (EPS_B * e0) % 9
        d00 = ed % 9                          # [CONN-DIH]:  d_00 = e_dih
        k = (5 * d00) % 9
        row = build_row(m, d00, a)
        i, sel = lookup(row)
        run.append({"p": p, "chi_mod9": chi % 9, "m": m, "zeta9bar": z9,
                    "e0": e0, "e_dih": ed, "e_dih_neg_sign_variant": ed_neg,
                    "a": a, "d00": d00, "k": k,
                    "a_mod3": a % 3, "k_mod3": k % 3,
                    "row_index": i, "in_symdiff": (i in (NN09 ^ NN12)) if i is not None else None,
                    "SELECT": sel})
say("")
say("R3  three-prime run   (eps_B = +1 ; d_00 = e_dih ; k = 5 d_00 ; a = e_0)")
say("     p   m  zeta9  e0  edih   a  d00   k   a%3 k%3  rowidx  symdiff  SELECT")
for x in run:
    say("   %4d %3d %5d %4d %5d %4d %4d %3d %5d %3d %7s %8s  %s"
        % (x["p"], x["m"], x["zeta9bar"], x["e0"], x["e_dih"], x["a"], x["d00"],
           x["k"], x["a_mod3"], x["k_mod3"], x["row_index"], x["in_symdiff"], x["SELECT"]))
OUT["three_prime_run"] = run
sels = {x["SELECT"] for x in run}
OUT["select_values_seen"] = sorted(sels)
OUT["all_in_symdiff_DC9"] = all(x["in_symdiff"] for x in run)
OUT["e0_equals_edih_mod3_P_CONN_B"] = all(x["e0"] % 3 == x["e_dih"] % 3 for x in run)
OUT["e0_equals_edih_mod9"] = all(x["e0"] == x["e_dih"] for x in run)
OUT["e_dih_sign_variant_agrees"] = all(x["e_dih"] == x["e_dih_neg_sign_variant"] for x in run)
OUT["G_C6_discriminating"] = all(x["a_mod3"] != 0 and x["k_mod3"] != 0 for x in run)
say("R3  [P-CONN-B] e0 = e_dih mod 3 in every cell :", OUT["e0_equals_edih_mod3_P_CONN_B"],
    " ; equal mod 9 too :", OUT["e0_equals_edih_mod9"])
say("R3  c_dih sign variant (-2^-7) gives the same e_dih :", OUT["e_dih_sign_variant_agrees"])
say("R3  [G-C6] discriminating (a,k both != 0 mod 3) :", OUT["G_C6_discriminating"])
say("R3  DC-9 every row lands in the 432-key symmetric difference :", OUT["all_in_symdiff_DC9"])
say("R4  SELECT values seen over 3 primes x 6 zeta_9bar =", sorted(sels))
OUT["SELECT"] = (sorted(sels)[0] if len(sels) == 1 else "INCONSISTENT")
OUT["eps_D_spec_C6"] = "k = eps_D * e_dih  =>  eps_D = 5 = 2^-1 mod 9 ; eps_D = -1 mod 3"
OUT["eps_D_mod3"] = -1
OUT["eps_D_raw"] = "d_00 = +e_dih  (raw 27-block r-exponent) -- the sign is +1 in raw form"
say("R4  eps_D (spec C6 sense, k = eps_D e_dih) = 5 mod 9 = -1 mod 3")
say("R4  eps_D (raw form, d_00 = eps * e_dih) = +1 -- SAME raw sign as the Belyi side,")
say("R4     the mod-3 reversal comes entirely from Thm 4.3's r^{2k} (k = 2^-1 d_00).")
OUT["raw_measurement_consistency"] = all(x["d00"] % 3 == x["a"] % 3 for x in run)
say("R4  raw measurement d_00 = a (mod 3) in every cell :", OUT["raw_measurement_consistency"])

with open(os.path.join(HERE, "connect_ben2_run_out.json"), "w", encoding="utf-8") as fh:
    json.dump(OUT, fh, indent=1, sort_keys=True, ensure_ascii=False)
say("\nwrote connect_ben2_run_out.json")
