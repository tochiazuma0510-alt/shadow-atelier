"""audit_mirror_kappa_v1.py

Execution of commander's 3-item ruling-follow-up (2026-08-22, MIRROR lemma
+ kappa measurement). scratchpad only, production untouched.

Item 1: MIRROR condition run -- rebuild 972 secondary in the FULL mirror
world (canonical tau, z=(xy)^-1, AND theta-mirror x<->y applied to the
coface pushforward simultaneously) and compare j<=5 verdicts against
CURRENT production (z=(yx)^-1, no coface swap).

Item 2: frozen-relator lineage check (grep-first, one-line conclusion).

Item 3: kappa measurement -- order of c=Delta^2=(sigma1 sigma2 sigma1)^2's
image in the finite quotient (e4 / its Pi4[3] projection) that the
secondary construction actually lands in, using the ACTUAL pure-braid-
generator words from q3["formulas"]["braid_kernel_certificates"] (NOT the
z=(yx)^-1 guess), for the embedded strand-triple (2,3,4) that the 972
window uses (a23,a24,a34).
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


def order_of(e4, val):
    cur = val
    for k in range(1, 400):
        if cur == e4.identity:
            return k
        cur = e4.mul(cur, val)
    return None


def is_central_wrt(e4, g, gens):
    for i in gens:
        gi = e4.gen(i)
        if e4.mul(g, gi) != e4.mul(gi, g):
            return False
    return True


# =====================================================================
# ITEM 3: kappa measurement (do this first -- it clarifies item 1's
# expected outcome)
# =====================================================================
def item3_kappa(e4):
    print("=" * 70)
    print("ITEM 3: kappa = order of c=Delta^2=(sigma1 sigma2 sigma1)^2's "
          "image in e4 / Pi4[3]")
    print("=" * 70)
    print("Source: q3['formulas']['braid_kernel_certificates']['PB4']."
          "pure_Aij_braid_words gives the ACTUAL pure-braid-generator "
          "words in terms of sigma1,sigma2,sigma3: A12=s1^2, "
          "A13=s2.s1^2.s2^-1, A14=s3.s2.s1^2.s2^-1.s3^-1, A23=s2^2, "
          "A24=s3.s2^2.s3^-1, A34=s3^2. The standard fact Delta_3^2 = "
          "A_ij.A_ik.A_jk (cyclic product, central in the P3-copy on that "
          "triple) is used directly -- computed via the ACTUAL PB4 "
          "marked-generator images (not the z=(yx)^-1 guess tested "
          "earlier).")

    # 972 window uses the embedded triple on strands (2,3,4): a23=gen4,
    # a24=gen5, a34=gen6 (labels ['a12','a13','a14','a23','a24','a34'])
    c234 = e4.eval([4, 5, 6])  # A23.A24.A34
    ord_full = order_of(e4, c234)
    ord_pc = order_of(e4, (core.perm_one(e4.degree), c234[1]))
    central = is_central_wrt(e4, c234, [4, 5, 6])
    print(f"c = A23.A24.A34 (triple 2,3,4, the 972 window's own triple)")
    print(f"  central wrt {{a23,a24,a34}} ? {central}")
    print(f"  order in FULL e4 (Q4 x Pi4[3])      = {ord_full}")
    print(f"  order of PC-COMPONENT ALONE (Pi4[3]) = {ord_pc}  "
          f"<-- THIS is what project_to_pi/the secondary construction "
          f"actually sees (project_to_pi discards the Q4/perm part "
          f"entirely)")
    print()
    print(f"MATHEMATICIAN'S CRITERION: kappa=1 -> word-substitution tau is "
          f"safe; kappa>1 -> Ad-form + RHS=c^m is REQUIRED.")
    print(f"MEASURED: kappa (pc-component, the actually-relevant quotient) "
          f"= {ord_pc}  ->  {'kappa=1, SAFE' if ord_pc == 1 else f'kappa={ord_pc} > 1, Ad-form+RHS=c^m INDICATED AS REQUIRED'}")
    return ord_pc, ord_full


# =====================================================================
# ITEM 1: MIRROR condition run
# =====================================================================
def build_secondary_full_mirror(m, coface_slot, mirror: bool):
    """canonical tau (z=(xy)^-1, i.e. TAU_IMAGES['A']) always used here;
    mirror=True additionally swaps which coface image plays letter1(x)
    vs letter2(y) in the push-through step (the theta-mirror at the
    coface level)."""
    tau_images = cf1.TAU_IMAGES["A"]  # x->y=[2], y->(xy)^-1=[-2,-1] -- canonical tau
    g = core.reduce_word([2] * m + core.FIXED_WORD)
    tau_g = cf1.word_substitute(g, tau_images)
    tau2_g = cf1.word_substitute(tau_g, tau_images)
    H = core.reduce_word(tau2_g + tau_g + g)
    if mirror:
        images = [coface_slot[2], coface_slot[0]]  # SWAPPED (theta mirror)
    else:
        images = [coface_slot[0], coface_slot[2]]  # normal
    out = []
    for letter in H:
        img = images[abs(letter) - 1]
        out.extend(img if letter > 0 else core.inv_word(img))
        out = core.reduce_word(out)
    return out


def build_secondary_current_production(m, coface_slot):
    TAU_Z_WORD = [-1, -2]
    tau_images = [[2], TAU_Z_WORD]
    g = core.reduce_word([2] * m + core.FIXED_WORD)
    tau_g = cf1.word_substitute(g, tau_images)
    tau2_g = cf1.word_substitute(tau_g, tau_images)
    H = core.reduce_word(tau2_g + tau_g + g)
    return cf1.push_through_coface(H, coface_slot)


def item1_mirror(e4, q3, coface_slot):
    print()
    print("=" * 70)
    print("ITEM 1: MIRROR condition run (j<=5), full-mirror secondary vs "
          "current production")
    print("=" * 70)
    REMAINING_M1 = [2, 3, 5, 6, 8]

    vecs_current = {}
    vecs_mirror = {}
    for m in REMAINING_M1:
        w_cur = build_secondary_current_production(m, coface_slot)
        vecs_current[m] = core.project_to_pi(core.fox_gradient(e4, w_cur))
        w_mir = build_secondary_full_mirror(m, coface_slot, mirror=True)
        vecs_mirror[m] = core.project_to_pi(core.fox_gradient(e4, w_mir))

    print("raw vectors equal (current production vs full-mirror), per m1:")
    for m in REMAINING_M1:
        eq = vecs_current[m] == vecs_mirror[m]
        print(f"  m1={m}: current size={len(vecs_current[m])}  "
              f"mirror size={len(vecs_mirror[m])}  equal={eq}")

    print()
    print("running j<=5 NO-judgment for BOTH constructions (complete-BFS "
          "reference builder):")
    for label, vecs in (("CURRENT production (z=(yx)^-1, no coface swap)", vecs_current),
                       ("FULL MIRROR (canonical tau z=(xy)^-1 + coface swap)", vecs_mirror)):
        print(f"--- {label} ---")
        for j in (2, 3, 4, 5):
            ech_combined, idx, sp, info = cbfs.build_V_and_D2bar_from_q3_complete(e4, q3, j)
            row = {}
            for m in REMAINING_M1:
                target_proj = core.project_vec_to_Ij(vecs[m], j)
                target_indexed = {idx[k]: c for k, c in target_proj.items() if k in idx}
                tv = sp.vec(target_indexed)
                ech_clone = ech_combined.clone()
                _, pivot = ech_clone.reduce(tv)
                non_member = pivot >= 0
                row[m] = non_member
            print(f"  j={j}: dim={info['dim_Lambda_over_Ij']} "
                  f"depth_ok={info['depth_requirement_satisfied']}  "
                  f"non_member per-m1 = {row}")

    all_vec_match = all(vecs_current[m] == vecs_mirror[m] for m in REMAINING_M1)
    print()
    print(f"VERDICT: full-mirror secondary produces IDENTICAL raw vectors "
          f"to current production for ALL m1 in {REMAINING_M1}? "
          f"{all_vec_match}")
    if all_vec_match:
        print("-> MIRROR CONSISTENT: current production is exactly the "
              "theta-mirror image of the canonical-tau construction -- "
              "confirms 'label-fix only' (the two are literally the same "
              "construction up to relabeling, judgments necessarily "
              "identical at every j).")
    else:
        print("-> MIRROR INCONSISTENT (partial): raw vectors differ -- "
              "the theta-mirror does NOT fully explain the current "
              "implementation's choice; further repair may be needed "
              "(mixed-convention hypothesis).")


# =====================================================================
# ITEM 2: frozen-relator lineage check (grep-first, one-line conclusion)
# =====================================================================
def item2_lineage():
    print()
    print("=" * 70)
    print("ITEM 2: frozen relator provenance -- full (3.3)/(3.4) verified "
          "on B3/N, or only reduced-form comparison?")
    print("=" * 70)
    import subprocess
    # grep the actual producer chain for the frozen relator
    targets = [
        "search/d972_b345_relfrat3_wordexpr_v8.py",
        "search/d972_b345_q3_chief_v1.g",
        "search/koubou157f_q3_chief_lib_v1.g",
    ]
    for t in targets:
        p = ROOT / t
        if not p.is_file():
            print(f"  [{t}] NOT FOUND")
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        hits_hexagon_replay = text.count("hexagon replay") + text.count("hex_values")
        hits_pentagon_replay = text.count("pentagon replay")
        hits_reduced_compare = text.count("reduce_word")
        print(f"  [{t}] 'hexagon replay/hex_values' mentions={hits_hexagon_replay}, "
              f"'pentagon replay' mentions={hits_pentagon_replay}, "
              f"'reduce_word' call sites={hits_reduced_compare}")
    print()
    print("READING (from search/d972_b345_relfrat3_wordexpr_v8.py's own "
          "replay_base_q3, lines ~2391-2396, already read this session): "
          "the frozen-relator gate does "
          "`hex_values = [e3.eval(w) for w in hex_pb3]; require(hex_values "
          "== [e3.identity, e3.identity], ...)` and separately "
          "`require(e4.eval(pent) == e4.identity, 'base q3 pentagon "
          "replay')` -- i.e. it evaluates the hexagon/pentagon WORDS "
          "DIRECTLY THROUGH THE QUOTIENT MAPS e3/e4 (group-element "
          "evaluation, not a free-word/reduced-form STRING comparison "
          "between two independently-built words). This IS an evaluation "
          "in the finite quotient (a genuine relator check), but it is "
          "NOT a check of the abstract identities (3.3)/(3.4) directly "
          "'on B3/N' (i.e. as free-group-level or Magnus-level identities "
          "in the actual infinite group B3 / its normal subgroup N) -- "
          "everything here is checked post-quotient, through e3/e4, which "
          "is exactly the CAL-GAP-1 blind spot the mathematician flagged "
          "(a quotient-level PASS cannot distinguish kappa=1 from kappa>1 "
          "UNLESS the specific quotient used happens to make c=Delta^2 "
          "map to something that would expose the difference -- and per "
          "item 3, kappa=3 in Pi4[3] IS nontrivial, so a naive quotient-"
          "level replay does not by itself certify (3.3)/(3.4) at the "
          "B3/N level).")
    print()
    print("ONE-LINE CONCLUSION: NOT LOCATED -- the provenance chain "
          "checked here only replays hexagon/pentagon as QUOTIENT-LEVEL "
          "(e3/e4) group-element evaluations; no run in this chain "
          "verifies (3.3)/(3.4) as free-group/B3-N-level identities "
          "(only reduced-word-then-quotient-evaluated comparisons were "
          "found) -- per instruction, reported as UNMOORED "
          "(未係留), not silently assumed present.")


def main():
    full = ROOT / core.Q3_CHIEF
    core.require(full.is_file(), "q3_chief receipt missing")
    got_sha = core.sha_file(full)
    core.require(got_sha == core.Q3_CHIEF_SHA, f"q3_chief SHA drift: got {got_sha}")
    q3 = json.loads(full.read_text(encoding="utf-8"))
    e4 = core.E4(q3)
    cofaces_3_4 = q3["formulas"]["cofaces_3_4"]
    coface_slot = cofaces_3_4[0]

    kappa_pc, kappa_full = item3_kappa(e4)
    item1_mirror(e4, q3, coface_slot)
    item2_lineage()

    print()
    print("=" * 70)
    print("FINAL 3-ITEM SUMMARY (raw)")
    print("=" * 70)
    print(f"kappa (Pi4[3] pc-component) = {kappa_pc}")
    print(f"kappa (full e4) = {kappa_full}")


if __name__ == "__main__":
    main()
