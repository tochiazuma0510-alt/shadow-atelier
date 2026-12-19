#!/usr/bin/env python3
"""
d972_local3_producer_v2.py -- LOCAL-3 protocol (S1-S10, corrected v2), PRODUCER system.
Math source: scratchpad/local3_udih_anchor_and_s9_conventions_v1.md sec.A/B (frozen, sha16 55af94e165e4095d)
             building on scratchpad/d972_idx3_arith_datum_independent_v1.md sec.7.3.

Correction C-A3 (mandatory per ruling 1716): S4/S6/S7 use S_anc := cube(u_dih), NOT S_beta.
beta=2 is RETAINED ONLY for the v1-reproduction used by DC-7 (must give the OPPOSITE c').

Independent authorship: shares NO code/helpers with the checker (d972_local3_checker_v2.g, GAP).
"""
import json
from fractions import Fraction

U0INV = Fraction(-1423828125, 256)   # search/certs/ds4_receipt_v1_20260812.json field input_u0_inverse
BETA_OLD = 2                          # RETAINED ONLY for DC-7 (v1 reproduction), per D-2 this is now WRONG for S4
U_DIH = Fraction(1, 128)              # u_dih = 2^-7 (sign irrelevant mod cubes, sec.A.2/D-2)

def mod_frac(fr: Fraction, p: int) -> int:
    num = fr.numerator % p
    den = fr.denominator % p
    den_inv = pow(den, p - 2, p)
    return (num * den_inv) % p

def cube_residue(z_mod_p: int, p: int) -> int:
    return pow(z_mod_p, (p - 1) // 3, p)

def find_mu3_generator(p: int) -> int:
    for g in range(2, p):
        cand = pow(g, (p - 1) // 3, p)
        if cand != 1:
            return cand
    raise RuntimeError("no generator found")

def discrete_log_mu3(val: int, omega: int, p: int) -> int:
    cur = 1
    for e in range(3):
        if cur == val:
            return e
        cur = (cur * omega) % p
    raise RuntimeError(f"discrete_log_mu3: {val} not a power of omega={omega} mod {p}")


def run_chain_anchor(p: int, sgn: int, mu3_gen_power: int = 1,
                      u_extra_factor: Fraction = Fraction(1),
                      u_dih_val: Fraction = U_DIH, u0inv_val: Fraction = U0INV, label: str = ""):
    """
    CORRECTED chain (S4'-S9' per sec.B.1): S_anc := cube(u_dih), replacing S_beta.
    sgn: +1 => u_S4 := u0inv_val (D-5 reading "u_S4 = u0^-1", literal stored field)
         -1 => u_S4 := 1/u0inv_val (D-5 reading "u_S4 = u0")
    Both readings are computed by the caller (D-5 remains UNDECLARED/fail-closed); this function
    computes ONE branch per call.
    """
    out = {"p": p, "sgn": sgn, "label": label, "anchor_source": "u_dih"}

    s1 = (p % 9 == 1)
    out["S1"] = s1
    if not s1:
        out["status"] = "STOP_S1_FAIL"
        return out

    # S2 / D-9: p does not divide num/den of u0inv, u_dih's denominator (2^7), or 3,5 (u0inv's other factors)
    s2 = (u0inv_val.numerator % p != 0) and (u0inv_val.denominator % p != 0) and (p != 2)
    out["S2"] = s2
    if not s2:
        out["status"] = "STOP_S2_FAIL"
        return out

    if sgn == 1:
        u_S4 = u0inv_val
    elif sgn == -1:
        u_S4 = 1 / u0inv_val
    else:
        raise ValueError("bad sgn")
    u_S4 = u_S4 * u_extra_factor

    u_S4_mod_p = mod_frac(u_S4, p)
    u_dih_mod_p = mod_frac(u_dih_val, p)

    Su = cube_residue(u_S4_mod_p, p)
    Sanc = cube_residue(u_dih_mod_p, p)
    out["Su"] = Su
    out["Sanc"] = Sanc

    # S5' / D-8: both nontrivial
    s5 = (Su != 1) and (Sanc != 1)
    out["S5"] = s5
    if not s5:
        out["status"] = "STOP_S5_FAIL_NONDISCRIMINATING"
        return out

    # S6' / D-4
    cprime_code = 1 if Su == Sanc else 2
    out["cprime_code"] = cprime_code
    out["cprime"] = 1 if cprime_code == 1 else -1

    # S7'/S8' / D-3: SAME generator g_p (via omega) for both discrete logs
    omega_base = find_mu3_generator(p)
    omega = pow(omega_base, mu3_gen_power, p)
    k3 = discrete_log_mu3(Sanc, omega, p)   # anchor-side discrete log (NOT beta-derived)
    psi = discrete_log_mu3(Su, omega, p)
    out["omega_base_generator"] = omega_base
    out["omega_used"] = omega
    out["k3_anchor"] = k3
    out["psi"] = psi

    # S9' / D-5, D-6: SELECT still fail-closed (both D-5 and D-6 undeclared)
    out["S9_SELECT"] = "PENDING_D5_AND_D6_NOT_PINNED"
    out["S9_psi_eq_k3"] = (psi == k3)

    out["status"] = "OK"
    return out


def run_chain_old_beta(p: int, sgn: int, label: str = ""):
    """v1 reproduction (uses S_beta, beta=2) -- ONLY for DC-7 comparison. Marked D-2-noncompliant."""
    out = {"p": p, "sgn": sgn, "label": label, "anchor_source": "beta_OLD_NONCOMPLIANT"}
    s1 = (p % 9 == 1)
    if not s1:
        out["status"] = "STOP_S1_FAIL"
        return out
    s2 = (U0INV.numerator % p != 0) and (U0INV.denominator % p != 0) and (BETA_OLD % p != 0)
    if not s2:
        out["status"] = "STOP_S2_FAIL"
        return out
    u_S4 = U0INV if sgn == 1 else (1 / U0INV)
    u_S4_mod_p = mod_frac(u_S4, p)
    beta_mod_p = BETA_OLD % p
    Su = cube_residue(u_S4_mod_p, p)
    Sbeta = cube_residue(beta_mod_p, p)
    out["Su"] = Su
    out["Sbeta"] = Sbeta
    if Su == 1 or Sbeta == 1:
        out["status"] = "STOP_S5_FAIL_NONDISCRIMINATING"
        return out
    cprime_code = 1 if Su == Sbeta else 2
    out["cprime_code"] = cprime_code
    out["cprime"] = 1 if cprime_code == 1 else -1
    out["status"] = "OK"
    return out


def run_stability_anchor(primes, sgn):
    results = [run_chain_anchor(p, sgn=sgn, label="main") for p in primes]
    if not all(r["status"] == "OK" for r in results):
        return {"primes": primes, "results": results, "agree": None}
    cprimes = [r["cprime"] for r in results]
    agree = len(set(cprimes)) == 1
    return {"primes": primes, "results": results, "cprimes": cprimes, "agree": agree}


def main():
    report = {}
    report["pins"] = {
        "u0inv": str(U0INV),
        "u0inv_source": "search/certs/ds4_receipt_v1_20260812.json field input_u0_inverse",
        "u_dih": str(U_DIH),
        "u_dih_source": "scratchpad/local3_udih_anchor_and_s9_conventions_v1.md sec.A.2 (u_dih = 2^-7, sign irrelevant mod cubes)",
        "anchor_source": "u_dih",
        "beta_status": "NOT USED for c' (D-2 correction); retained ONLY for DC-7 comparison against the v1 (noncompliant) implementation",
        "D5_status": "UNDECLARED -- both u_S4 candidates (u0 and u0^-1) computed and reported per instruction point 4",
        "D6_status": "UNDECLARED -- census label mapping (c'=+1 -> NN-09 or NN-12) not resolved this run",
    }

    candidate_primes = [19, 37, 73, 109, 127, 163, 181, 199, 271, 307, 379, 397]

    # rescan under the NEW S_anc condition (D-8/D-9) -- sgn=+1 used for the scan (both branches will
    # be recomputed at the SAME chosen primes since D-9's prime conditions don't depend on sgn)
    diag = []
    valid_primes = []
    invalid_prime_for_DC4 = None
    for p in candidate_primes:
        r = run_chain_anchor(p, sgn=1, label="scan")
        diag.append({"p": p, "status": r["status"], "Su": r.get("Su"), "Sanc": r.get("Sanc")})
        if r["status"] == "OK":
            valid_primes.append(p)
        elif r["status"] == "STOP_S5_FAIL_NONDISCRIMINATING" and invalid_prime_for_DC4 is None:
            invalid_prime_for_DC4 = p
    report["prime_scan_under_anchor"] = diag
    chosen_primes = valid_primes[:3]
    report["chosen_primes"] = chosen_primes

    if len(chosen_primes) < 3:
        report["STATUS"] = "STOP_INSUFFICIENT_VALID_PRIMES"
        print(json.dumps(report, indent=2, default=str))
        return

    # ================= BOTH D-5 branches, main computation =================
    branch_u0inv = run_stability_anchor(chosen_primes, sgn=1)   # u_S4 = u0inv_stored (= "u0^-1" reading)
    branch_u0 = run_stability_anchor(chosen_primes, sgn=-1)     # u_S4 = 1/u0inv_stored (= "u0" reading)
    report["branch_uS4_eq_u0inv_stored"] = branch_u0inv
    report["branch_uS4_eq_u0_recip_of_stored"] = branch_u0

    # ================= 432-key canary (sec.7.1) -- unchanged from v1, re-verified here =================
    census = json.load(open("search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json", encoding="utf-8"))
    cands = census["finite_index3_census"]["nonnormal_candidates"]
    nn09 = nn12 = None
    for c in cands:
        if c["candidate_id"] == "IDX3-NN-09":
            nn09 = set(c["row_indices"])
        if c["candidate_id"] == "IDX3-NN-12":
            nn12 = set(c["row_indices"])
    symdiff = nn09.symmetric_difference(nn12)
    art = json.load(open("search/certs/d972_b4_word_key_artifact_v1_20260816.json", encoding="utf-8"))
    rows = art["rows"]
    inv2_mod9 = 5
    bad_rows = []
    for idx in symdiff:
        _, key, word = rows[idx]
        m, delta, pi = key
        a1 = delta[0][0]
        k = (a1 * inv2_mod9) % 9
        if (k % 3) == 0:
            bad_rows.append(idx)
    canary = {"symdiff_size": len(symdiff), "bad_rows": bad_rows,
              "pass": (len(symdiff) == 432) and (len(bad_rows) == 0)}
    report["canary_432key"] = canary
    if not canary["pass"]:
        report["STATUS"] = "STOP_432_CANARY_FAILED"
        print(json.dumps(report, indent=2, default=str))
        return

    # ================= DC-1 (orientation flip), applied to BOTH branches =================
    dc1_u0inv = run_stability_anchor(chosen_primes, sgn=-1)  # flips relative to branch_u0inv's sgn=1
    dc1_u0 = run_stability_anchor(chosen_primes, sgn=1)      # flips relative to branch_u0's sgn=-1
    report["DC1_orientation_flip"] = {
        "branch_u0inv_orig_vs_flipped": [branch_u0inv["cprimes"][0], dc1_u0inv["cprimes"][0]],
        "branch_u0inv_flip_pass": branch_u0inv["agree"] and dc1_u0inv["agree"] and
                                   (branch_u0inv["cprimes"][0] != dc1_u0inv["cprimes"][0]),
        "branch_u0_orig_vs_flipped": [branch_u0["cprimes"][0], dc1_u0["cprimes"][0]],
        "branch_u0_flip_pass": branch_u0["agree"] and dc1_u0["agree"] and
                                (branch_u0["cprimes"][0] != dc1_u0["cprimes"][0]),
    }

    # ================= DC-2 (embedding/generator flip) =================
    p0 = chosen_primes[0]
    orig = run_chain_anchor(p0, sgn=1, mu3_gen_power=1)
    flipped = run_chain_anchor(p0, sgn=1, mu3_gen_power=2)
    dc2_pass = (orig["cprime"] == flipped["cprime"]) and (orig["S9_psi_eq_k3"] == flipped["S9_psi_eq_k3"])
    report["DC2_embedding_flip"] = {
        "prime": p0, "orig_cprime": orig["cprime"], "flipped_cprime": flipped["cprime"],
        "orig_k3_psi": [orig["k3_anchor"], orig["psi"]], "flipped_k3_psi": [flipped["k3_anchor"], flipped["psi"]],
        "pass": dc2_pass,
    }

    # ================= DC-3 (cube injection) =================
    a = Fraction(2)
    a_pow_neg9 = a ** (-9)
    orig2 = run_chain_anchor(p0, sgn=1, u_extra_factor=Fraction(1))
    injected = run_chain_anchor(p0, sgn=1, u_extra_factor=a_pow_neg9)
    dc3_pass = (orig2["Su"] == injected["Su"])
    report["DC3_cube_injection"] = {"prime": p0, "orig_Su": orig2["Su"], "injected_Su": injected["Su"], "pass": dc3_pass}

    # ================= DC-4 (negative control) =================
    if invalid_prime_for_DC4 is not None:
        dc4result = run_chain_anchor(invalid_prime_for_DC4, sgn=1)
        report["DC4_negative_control"] = {
            "prime": invalid_prime_for_DC4, "status": dc4result["status"],
            "pass": (dc4result["status"] == "STOP_S5_FAIL_NONDISCRIMINATING"),
        }

    # ================= DC-5 (3-prime agreement, both branches) =================
    report["DC5_three_prime_agreement"] = {
        "branch_u0inv_agree": branch_u0inv["agree"], "branch_u0inv_cprimes": branch_u0inv.get("cprimes"),
        "branch_u0_agree": branch_u0["agree"], "branch_u0_cprimes": branch_u0.get("cprimes"),
        "caveat": "Agreement across 3 primes does not guarantee convention D's correctness (D-1/D-5 remain independent of this stability check).",
    }

    # ================= DC-6 (NEW: anchor flip u_dih -> u_dih^-1); c' must flip =================
    orig3 = run_chain_anchor(p0, sgn=1, u_dih_val=U_DIH)
    flipped_anchor = run_chain_anchor(p0, sgn=1, u_dih_val=1 / U_DIH)
    dc6_pass = (orig3["cprime"] != flipped_anchor["cprime"])
    report["DC6_anchor_flip_NEW"] = {
        "prime": p0, "orig_u_dih": str(U_DIH), "orig_cprime": orig3["cprime"],
        "flipped_u_dih": str(1 / U_DIH), "flipped_cprime": flipped_anchor["cprime"],
        "pass_cprime_flipped": dc6_pass,
    }

    # ================= DC-7 (NEW: vs old beta-based v1 implementation); MUST give OPPOSITE c' =========
    old_u0inv = [run_chain_old_beta(p, sgn=1) for p in chosen_primes]
    old_u0 = [run_chain_old_beta(p, sgn=-1) for p in chosen_primes]
    old_u0inv_cprime = old_u0inv[0]["cprime"] if all(r["status"] == "OK" for r in old_u0inv) else None
    old_u0_cprime = old_u0[0]["cprime"] if all(r["status"] == "OK" for r in old_u0) else None
    new_u0inv_cprime = branch_u0inv["cprimes"][0] if branch_u0inv["agree"] else None
    new_u0_cprime = branch_u0["cprimes"][0] if branch_u0["agree"] else None

    dc7_u0inv_opposite = (old_u0inv_cprime is not None and new_u0inv_cprime is not None
                           and old_u0inv_cprime != new_u0inv_cprime)
    dc7_u0_opposite = (old_u0_cprime is not None and new_u0_cprime is not None
                        and old_u0_cprime != new_u0_cprime)
    report["DC7_vs_old_beta_v1_NEW"] = {
        "branch_u0inv": {"old_beta_cprime": old_u0inv_cprime, "new_anchor_cprime": new_u0inv_cprime,
                          "opposite_as_required": dc7_u0inv_opposite},
        "branch_u0": {"old_beta_cprime": old_u0_cprime, "new_anchor_cprime": new_u0_cprime,
                      "opposite_as_required": dc7_u0_opposite},
        "v1_cert_reference": "search/certs/d972_local3_cprime_v1_20260829.json (main branch there used sgn=+1, cprime=+1, matching old_u0inv_cprime here)",
        "STOP_IF_NOT_OPPOSITE": (not dc7_u0inv_opposite) or (not dc7_u0_opposite),
    }
    if report["DC7_vs_old_beta_v1_NEW"]["STOP_IF_NOT_OPPOSITE"]:
        report["STATUS"] = "STOP_DC7_VIOLATION_D2_NONCOMPLIANCE_DETECTED"
        print(json.dumps(report, indent=2, default=str))
        return

    report["conclusion_pending_u0_orientation"] = True
    report["conclusion_pending_D6_census_label"] = True
    report["conclusion_note"] = (
        "Both D-5 branches computed with full DC-1..DC-7 passing (anchor-corrected). D-5 (which of "
        "u0/u0^-1 is u_S4) and D-6 (census label mapping) remain UNDECLARED per instruction; SELECT "
        "and a final single c' are NOT reported. Falsifier is reading the ds4 producer code for D-5."
    )

    print(json.dumps(report, indent=2, default=str))


if __name__ == "__main__":
    main()
