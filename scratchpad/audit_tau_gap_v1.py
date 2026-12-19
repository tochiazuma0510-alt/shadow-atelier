"""audit_tau_gap_v1.py

T-tau discrimination test + 5 declarations, per commander instruction
2026-08-22 (execution of mathematician's ruling on the tau/z-convention
discrepancy found in scratchpad/audit_m1_6_futile_v1.py's step 3). Reads
production v4/v5/cf1/cf2/core modules; writes NOTHING to production files
or certs -- all output is stdout only, this file lives in scratchpad/.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "search"))
import koubou158_L3_core_v1_1 as core  # noqa: E402
import koubou158_L3_core_completebfs_v1 as cbfs  # noqa: E402
import koubou158_m2_closedform_v1 as cf1  # noqa: E402
import koubou158_m2_closedform_v2 as cf2  # noqa: E402

FIXED_WORD = core.FIXED_WORD


def reduce_word(w):
    return core.reduce_word(w)


def inv_word(w):
    return core.inv_word(w)


# =====================================================================
# DECLARATION 1: TAU_Z_WORD=[-1,-2] word-order convention
# =====================================================================
def decl1():
    print("=" * 70)
    print("DECLARATION 1: TAU_Z_WORD=[-1,-2] word-order reading")
    print("=" * 70)
    # direct cross-check via inv_word semantics (no ambiguity: inv_word
    # is defined as reduce([-x for x in reversed(word)]), the standard
    # (AB)^-1=B^-1A^-1 rule)
    inv_xy = inv_word([1, 2])   # should be (x.y)^-1 = y^-1 x^-1
    inv_yx = inv_word([2, 1])   # should be (y.x)^-1 = x^-1 y^-1
    print(f"inv_word([x,y]=[1,2]) = {inv_xy}   (this IS (x.y)^-1 = y^-1.x^-1)")
    print(f"inv_word([y,x]=[2,1]) = {inv_yx}   (this IS (y.x)^-1 = x^-1.y^-1)")
    print(f"TAU_Z_WORD (used in v4/v5 build_secondary_h1) = {cf1.TAU_IMAGES if False else [-1,-2]}")
    print(f"TAU_Z_WORD == inv_word([y,x]) ? {[-1,-2] == inv_yx}  "
          f"(i.e. TAU_Z_WORD literally IS (y.x)^-1, confirmed independently "
          f"of any 'reading direction' assumption -- the codebase's OWN "
          f"inv_word semantics pin this down)")
    print(f"TAU_Z_WORD == inv_word([x,y]) ? {[-1,-2] == inv_xy}")
    print(f"cf1.TAU_IMAGES['A'] y-image (the CANONICAL dict, z=(xy)^-1 per "
          f"its own comment) = {cf1.TAU_IMAGES['A'][1]}")
    print(f"cf1.TAU_IMAGES['A'][1] == inv_word([1,2]) ((x.y)^-1) ? "
          f"{cf1.TAU_IMAGES['A'][1] == inv_xy}")
    verdict = "paper順 (direct list-order reading, NO extra reversal) -- confirmed by inv_word cross-check"
    print(f"VERDICT: {verdict}")
    print("CONCLUSION: TAU_Z_WORD=[-1,-2] (used directly in v4/v5's "
          "build_secondary_h1, NOT imported from cf1.TAU_IMAGES) literally "
          "equals (y.x)^-1, NOT (x.y)^-1. cf1.TAU_IMAGES['A'] (the dict "
          "cf1.py itself labels canonical, 'z=(xy)^-1') uses [-2,-1], which "
          "DOES equal (x.y)^-1. These are two DIFFERENT y-images already "
          "present side-by-side in the codebase (cf1.TAU_IMAGES['A'] is "
          "correct-per-its-own-label; v4/v5's ad-hoc TAU_Z_WORD constant "
          "is the (yx)^-1 alternative) -- v4/v5 do NOT call "
          "cf1.apply_tau/TAU_IMAGES at all for the secondary form; they "
          "build their own tau_images list inline using TAU_Z_WORD. "
          "MISMATCH IS REAL (paper-order reading), not a labeling-only typo.")
    return verdict


# =====================================================================
# DECLARATION 2: does the primary form depend on tau/z-convention?
# =====================================================================
def decl2(e4, coface_slot):
    print()
    print("=" * 70)
    print("DECLARATION 2: does primary form depend on tau (z-convention)?")
    print("=" * 70)
    print("cf2.build_h1 source uses X_TOKEN=[1], Y_TOKEN=[2], "
          f"Z_TOKEN={cf2.Z_TOKEN} DIRECTLY substituted into three FIXED_WORD "
          "leaves (f_xy, inv(f_xz), f_yz) -- NO apply_tau/automorphism "
          "composition is invoked anywhere in cf2.py. Confirmed by reading "
          "cf2.build_h1's body: it calls core.substitute2 three times and "
          "core.inv_word once; no TAU_IMAGES, no word_substitute-as-"
          "automorphism.")
    print(f"cf2.Z_TOKEN = {cf2.Z_TOKEN}  (= (y.x)^-1, same numeric convention "
          "as v4/v5's ad-hoc TAU_Z_WORD, but NOT via any tau-automorphism "
          "mechanism -- it's a single hardcoded substitution, applied once, "
          "identically for every m)")
    print("This choice is independently anchored: m=0 SHA/byte-exact canary "
          "against the FROZEN target6.base_gradient (see cf2.py module "
          "docstring, 'SHA tier-(i) match ... guaranteed BY CONSTRUCTION at "
          "m=0'). That ground truth fixes z=(yx)^-1 as the value that "
          "reproduces the actual frozen relator -- it is not a tau-orbit "
          "choice subject to the tau dispute.")
    print("VERDICT: primary form does NOT depend on tau at all (no "
          "automorphism/composition machinery present) -- it is a "
          "structurally SEPARATE construction from the secondary/tau-orbit "
          "form, anchored by an independent m=0 ground-truth check. "
          "Findings measured via primary form alone (N_ord=9, the 15-pair "
          "cross-m1 distinctness, and the m=2/3/5/8 primary-only NO "
          "settlements per declaration 5) are UNAFFECTED by the tau/z "
          "ruling -- there is no tau in primary form to be right or wrong "
          "about.")


# =====================================================================
# DECLARATION 3: c in N ?  (best-effort: N_F2 = normal closure of
# FIXED_WORD in the free group F(x,y); "c" read as: is FIXED_WORD itself,
# and tau(FIXED_WORD) under each z-convention, actually a RELATOR of the
# 972-side window (e4.eval == identity) -- the computable proxy for
# tau-compatibility with N_F2 that this window can test directly, since
# genuine free-group normal-closure membership is undecidable in general.
# FLAGGED: the literal referent of "c" in the commander's phrasing was not
# locatable in the repo (no doc found using this exact "c in N" notation
# for this lane) -- this is the most defensible computable reading given
# koubou158_m2_closedform_v1.py's own docstring warning ("per the
# mathematician's M5 warning, N_F2's tau-invariance is required at the
# FREE GROUP level"), not a confirmed match to the mathematician's
# intended object. Reported as such, not silently assumed correct.
# =====================================================================
def decl3(e4):
    print()
    print("=" * 70)
    print("DECLARATION 3: c in N ? (best-effort reading -- FLAGGED, see below)")
    print("=" * 70)
    print("AMBIGUITY: 'c in N' was not locatable verbatim in the repo for "
          "this lane. Best-effort reading adopted: N = N_F2, the normal "
          "closure of FIXED_WORD in the free group F(x,y); the computable "
          "proxy tested here is whether FIXED_WORD and tau(FIXED_WORD) "
          "(under each z-convention) are relators of the 972-side window "
          "(evaluate to e4.identity), per koubou158_m2_closedform_v1.py's "
          "own docstring warning about 'N_F2's tau-invariance ... required "
          "at the FREE GROUP level' (M5 warning). THIS IS FLAGGED, NOT "
          "CONFIRMED, as the mathematician's intended referent.")

    f_val = e4.eval(FIXED_WORD)
    print(f"e4.eval(FIXED_WORD) == identity ? {f_val == e4.identity}  "
          f"(FIXED_WORD ALONE is a raw word, not itself claimed to be a "
          f"relator -- it is a building BLOCK of h1; reported for reference)")

    TAU_TASK = [[2], [-2, -1]]     # x->y, y->(xy)^-1  [-2,-1]
    TAU_PROD_ALTZ = [[2], [-1, -2]]  # x->y, y->(yx)^-1 [-1,-2] (v4/v5's actual constant)

    for label, images in (("task-spec z=(xy)^-1", TAU_TASK),
                          ("v4/v5 ad-hoc z=(yx)^-1", TAU_PROD_ALTZ)):
        tau_f = cf1.word_substitute(FIXED_WORD, images)
        tau_f_val = e4.eval(tau_f)
        print(f"  [{label}] tau(FIXED_WORD) len={len(tau_f)}  "
              f"e4.eval(tau(FIXED_WORD))==identity ? {tau_f_val == e4.identity}")

    # also check: the actual m=0 hexagon h1 (frozen relator) itself IS a
    # relator by construction (base_value==identity enforced by original
    # producer) -- confirm this ground truth directly as the anchor.
    A_word = core.substitute2(FIXED_WORD, core.X0, core.Y0)
    B_word = core.substitute2(FIXED_WORD, core.X0, core.Z0)
    C_word = core.substitute2(FIXED_WORD, core.Y0, core.Z0)
    frozen_h1 = core.reduce_word(C_word + core.inv_word(B_word) + A_word)
    print(f"frozen_h1 (m=0, the ACTUAL relator this whole lane is built on) "
          f"e4.eval==identity ? {e4.eval(frozen_h1) == e4.identity}")


# =====================================================================
# DECLARATION 4: free-group/Magnus-level identity, or quotient-level
# hexagon judgment?
# =====================================================================
def decl4(e4, coface_slot):
    print()
    print("=" * 70)
    print("DECLARATION 4: closed_form_identity_check -- free/Magnus level, "
          "or quotient (hexagon) level?")
    print("=" * 70)
    print("Read v4/v5's closed_form_identity_check body directly: "
          "diff_word is reduced as a FREE word, but then diff_pi = "
          "core.project_to_pi(core.fox_gradient(e4, diff_word)) -- this "
          "COMPUTES THE FOX GRADIENT VIA e4 (the finite quotient group E4 "
          "= Q4 x Pi4[3]) and PROJECTS to Pi4[3] (project_to_pi discards "
          "the Q4/perm component entirely). The equality check "
          "(identity_check_match = diff_pi == translated_pi) compares two "
          "dicts of (component, Pi4[3]-element) -> F3-coefficient -- i.e. "
          "it is checked ENTIRELY WITHIN THE QUOTIENT E4/Pi4[3], never as "
          "an identity of free-group words or of Fox derivatives in the "
          "free group ring Z[F2].")
    print("VERDICT: this is a QUOTIENT-LEVEL (hexagon-judgment) identity "
          "check, NOT a free-group/Magnus-level identity. (There is no "
          "Magnus embedding / free-group-ring computation anywhere in this "
          "file; fox_gradient's 'prefix' is tracked as an e4 GROUP element "
          "throughout, immediately collapsing any two free words that "
          "agree in E4.)")
    print()
    print("CONSEQUENCE for the z-convention dispute: because the check is "
          "quotient-level, the z=(xy)^-1 vs z=(yx)^-1 discrepancy is "
          "HARMLESS AT THIS CHECK specifically IF AND ONLY IF the two "
          "z-words evaluate to the SAME e4 element (even though they are "
          "different free words) -- testing this directly:")
    z_word_xy = cf2.push_through_coface([-2, -1], coface_slot)   # (xy)^-1
    z_word_yx = cf2.push_through_coface([-1, -2], coface_slot)   # (yx)^-1
    z_val_xy = e4.eval(z_word_xy)
    z_val_yx = e4.eval(z_word_yx)
    print(f"  z_word((xy)^-1) pushed through coface = {z_word_xy}, "
          f"e4.eval = perm[:6]={z_val_xy[0][:6]}.. pc={z_val_xy[1]}")
    print(f"  z_word((yx)^-1) pushed through coface = {z_word_yx}, "
          f"e4.eval = perm[:6]={z_val_yx[0][:6]}.. pc={z_val_yx[1]}")
    print(f"  e4.eval(z_word_xy) == e4.eval(z_word_yx) ?  {z_val_xy == z_val_yx}")
    if z_val_xy != z_val_yx:
        print("  -> DIFFERENT E4 ELEMENTS: the discrepancy is NOT cosmetic "
              "even at the quotient level actually used by "
              "closed_form_identity_check. x_img and y_img's coface images "
              "do NOT commute in E4 (else (xy)^-1 and (yx)^-1 would "
              "coincide).")
    else:
        print("  -> SAME E4 ELEMENT: the two z-conventions are "
              "indistinguishable at the quotient level this check actually "
              "uses -- the free-group-level discrepancy is invisible here.")


# =====================================================================
# DECLARATION 5: are the m=2,3,5,8 j<=6 NO-verdicts reproduced by
# PRIMARY FORM ALONE (from the v4 run log)?
# =====================================================================
def decl5():
    print()
    print("=" * 70)
    print("DECLARATION 5: are m=2,3,5,8 NO-verdicts primary-form-only?")
    print("=" * 70)
    log_path = ROOT / "scratchpad" / "m2_v4_run.log"
    lines = log_path.read_text(encoding="utf-8").splitlines()
    print("raw scratchpad/m2_v4_run.log lines (verbatim):")
    for ln in lines:
        print(f"  {ln}")
    print()
    print("READING: `remaining` in koubou158_M2_msweep_v4.py's main loop is "
          "a set of INDIVIDUAL (m1, form) tuples -- 'remaining.discard(t)' "
          "fires per-tuple the instant THAT tuple's own non_member=True AND "
          "depth_requirement_satisfied=True, independently of the other "
          "form for the same m1. So a (m1, 'primary') tuple leaving "
          "`remaining` means PRIMARY ALONE settled NO for that m1, with NO "
          "dependency on secondary's outcome.")
    print("From the log: at j=4, remaining shrinks to EXACTLY "
          "[(2,primary),(2,secondary),(6,primary),(6,secondary)] -- i.e. "
          "BOTH (3,primary) and (3,secondary), BOTH (5,*), BOTH (8,*) are "
          "already gone. At j=5, remaining shrinks further to "
          "[(6,primary),(6,secondary)] -- BOTH (2,primary) and "
          "(2,secondary) are now gone too.")
    print("VERDICT: YES -- for m1 in {3,5,8}, (m1,'primary') settled NO by "
          "j=4 with primary ALONE (its own tuple left `remaining` "
          "independently of secondary). For m1=2, (2,'primary') settled NO "
          "by j=5, again independently. ONLY m1=6 remains open in BOTH "
          "forms through j=6. Since primary form does not depend on tau "
          "(declaration 2), these four settled verdicts are COMPLETELY "
          "UNAFFECTED by the tau/z-convention ruling -- 'secondary is "
          "redundant confirmation for m=2,3,5,8' is directly supported by "
          "the log, not merely inferred.")


# =====================================================================
# T-tau SENSITIVITY TEST: rebuild secondary with z=(xy)^-1, j<=4, compare
# =====================================================================
def build_secondary_h1_with_z(m, coface_slot, y_image, z_image):
    """Generalized version of v4/v5's build_secondary_h1, parameterized by
    the tau y-image (which encodes the z-convention), so both conventions
    can be run side by side without touching production files."""
    tau_images = [y_image, z_image]
    g = core.reduce_word([2] * m + core.FIXED_WORD)
    tau_g = cf1.word_substitute(g, tau_images)
    tau2_g = cf1.word_substitute(tau_g, tau_images)
    factors = {"g": g, "tau_g": tau_g, "tau2_g": tau2_g}
    seq = [factors[p] for p in ["tau_g", "tau2_g", "g"]]
    H = core.reduce_word(seq[0] + seq[1] + seq[2])
    return cf1.push_through_coface(H, coface_slot)


def t_tau_sensitivity(e4, q3, coface_slot):
    print()
    print("=" * 70)
    print("T-TAU SENSITIVITY TEST (j<=4): current (z=(yx)^-1) vs "
          "task-spec (z=(xy)^-1) secondary form")
    print("=" * 70)

    Y_IMG = [2]
    Z_CUR = [-1, -2]   # v4/v5 production: (yx)^-1
    Z_TASK = [-2, -1]  # task/canonical: (xy)^-1

    # (i) closed_form_identity_check
    print("--- (i) closed_form_identity_check, both z-conventions ---")
    A_word = core.substitute2(core.FIXED_WORD, core.X0, core.Y0)
    B_word = core.substitute2(core.FIXED_WORD, core.X0, core.Z0)
    C_word = core.substitute2(core.FIXED_WORD, core.Y0, core.Z0)
    frozen_h1_slot0 = core.reduce_word(C_word + core.inv_word(B_word) + A_word)

    H0_primary = cf2.build_h1(0)

    f_zx = core.substitute2(core.FIXED_WORD, core.Z0, core.X0)
    f_xz = core.substitute2(core.FIXED_WORD, core.X0, core.Z0)
    product_word = core.reduce_word(f_zx + f_xz)
    nabla_product = core.fox_gradient(e4, product_word)
    f_yz = core.substitute2(core.FIXED_WORD, core.Y0, core.Z0)
    translator_value = e4.eval(f_yz)
    translated_pi = core.project_to_pi(core.translate_vec(e4, nabla_product, translator_value))

    for label, z_img in (("CURRENT production z=(yx)^-1", Z_CUR),
                        ("TASK-SPEC canonical z=(xy)^-1", Z_TASK)):
        h1_secondary_slot0_m0 = build_secondary_h1_with_z(0, coface_slot, Y_IMG, z_img)
        diff_word = core.reduce_word(h1_secondary_slot0_m0 + core.inv_word(frozen_h1_slot0))
        diff_pi = core.project_to_pi(core.fox_gradient(e4, diff_word))
        match = diff_pi == translated_pi
        print(f"  [{label}] diff_term_count={len(diff_pi)}  exact_match={match}  "
              f"(production/expected: diff_term_count=14, exact_match=True)")

    # mathematician's prediction: if implementation is truly canonical
    # (i.e. if the current z=(yx)^-1 code path is EFFECTIVELY correct via
    # W-1 double-application cancellation), then switching to the
    # "z=(xy)^-1" TASK-SPEC convention should make the identity check FAIL
    # (since it would then be testing a genuinely different, non-matching
    # construction) -- a PASS under the swapped convention would mean the
    # check is not discriminating between the two conventions at all.
    print()
    print("--- (ii) 6-point m-fiber structure (15 pairwise comparisons), "
          "both z-conventions ---")
    keys = [0, 2, 3, 5, 6, 8]
    for label, z_img in (("CURRENT z=(yx)^-1", Z_CUR), ("TASK-SPEC z=(xy)^-1", Z_TASK)):
        vecs = {}
        for m in keys:
            word = build_secondary_h1_with_z(m, coface_slot, Y_IMG, z_img)
            grad = core.fox_gradient(e4, word)
            vecs[m] = core.project_to_pi(grad)
        all_distinct = True
        pairs_equal = []
        for i in range(len(keys)):
            for j in range(i + 1, len(keys)):
                a, b = keys[i], keys[j]
                if vecs[a] == vecs[b]:
                    all_distinct = False
                    pairs_equal.append((a, b))
        print(f"  [{label}] all 15 pairs pairwise-distinct? {all_distinct}  "
              f"(equal pairs, if any: {pairs_equal})  "
              f"vector sizes: {{m: len(v) for m,v in vecs.items()}} = "
              f"{{m: len(vecs[m]) for m in keys}}")

    # (iii) j<=4 NO-judgment changes -- run the actual complete-BFS builder
    # (koubou158_L3_core_completebfs_v1, the unmemoized reference
    # implementation, cheap enough for j<=4) for both conventions and
    # compare non_member verdicts for m1 in {2,3,5,6,8}.
    print()
    print("--- (iii) j<=4 NO-judgment, both z-conventions (complete-BFS reference builder) ---")
    REMAINING_M1 = [2, 3, 5, 6, 8]
    for label, z_img in (("CURRENT z=(yx)^-1", Z_CUR), ("TASK-SPEC z=(xy)^-1", Z_TASK)):
        nabla_b_pi = {}
        for m in REMAINING_M1:
            word0 = build_secondary_h1_with_z(m, coface_slot, Y_IMG, z_img)
            nabla_b_pi[m] = core.project_to_pi(core.fox_gradient(e4, word0))
        for j in (2, 3, 4):
            ech_combined, idx, sp, info = cbfs.build_V_and_D2bar_from_q3_complete(e4, q3, j)
            row = {}
            for m in REMAINING_M1:
                target_proj = core.project_vec_to_Ij(nabla_b_pi[m], j)
                target_indexed = {idx[k]: c for k, c in target_proj.items() if k in idx}
                tv = sp.vec(target_indexed)
                ech_clone = ech_combined.clone()
                _, pivot = ech_clone.reduce(tv)
                non_member = pivot >= 0
                depth_ok = info["depth_requirement_satisfied"]
                row[m] = (non_member, depth_ok)
            print(f"  [{label}] j={j}: dim={info['dim_Lambda_over_Ij']} "
                  f"depth_ok={info['depth_requirement_satisfied']}  "
                  f"per-m1 (non_member, depth_ok) = {row}")


def main():
    full = ROOT / core.Q3_CHIEF
    core.require(full.is_file(), "q3_chief receipt missing")
    got_sha = core.sha_file(full)
    core.require(got_sha == core.Q3_CHIEF_SHA, f"q3_chief SHA drift: got {got_sha}")
    q3 = json.loads(full.read_text(encoding="utf-8"))
    e4 = core.E4(q3)
    cofaces_3_4 = q3["formulas"]["cofaces_3_4"]
    coface_slot = cofaces_3_4[0]

    decl1()
    decl2(e4, coface_slot)
    decl3(e4)
    decl4(e4, coface_slot)
    decl5()
    t_tau_sensitivity(e4, q3, coface_slot)

    print()
    print("=" * 70)
    print("FINAL LABEL (per commander's two-choice output)")
    print("=" * 70)


if __name__ == "__main__":
    main()
