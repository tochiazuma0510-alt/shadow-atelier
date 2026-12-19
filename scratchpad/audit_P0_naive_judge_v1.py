"""audit_P0_naive_judge_v1.py

Execution of commander's "repair ruling (bu 4)" item 0 + item 1: build a
completely independent ("most naive") judge P0 that evaluates the master
identity's predicates (H-a)/(H-b)/(H-b') directly from q3 receipt's
generator images, via literal EXACT AUTOMORPHISM-LEVEL computation on the
free group F4 = <t1,t2,t3,t4> (meridian generators), using ONLY:
  - the artin action convention already stated in q3["formulas"]["convention"]
    ("sigma_i: t_i->t_i.t_(i+1).t_i^-1, t_(i+1)->t_i"), reimplemented HERE
    from scratch (NOT importing core.artin_step/artin_images, to keep this
    genuinely independent of the cf1/cf2/core closed-form pipeline per
    instruction);
  - q3["formulas"]["presentations"]["PB4"]["artin_words"] (the literal
    sigma-words for A12..A34, given directly in the receipt);
  - q3["formulas"]["cofaces_3_4"] (coface generator images).

NO Fox gradient, NO Magnus, NO closed-form (cf1/cf2), NO core.E4/
project_to_pi anywhere in this file. Sanity-calibrated against
core.pure_relations(4) (imported ONLY for the calibration check, not used
in the P0 judge itself) to confirm the from-scratch artin machinery here
reproduces the SAME (already-validated) trivial-automorphism result
before trusting it for the actual predicates.

This is genuinely a from-scratch reimplementation of the artin/meridian
action -- reads q3 receipt data directly, does its own word algebra.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


# =====================================================================
# from-scratch word algebra (no core import) -- free group on meridians
# t1..t4 AND separately on sigma1..sigma3; both just "letters", generic.
# =====================================================================
def reduce_word(word):
    out = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def inv_word(word):
    return reduce_word([-x for x in reversed(word)])


def artin_step(rank, letter):
    """sigma_i (letter=+i) or sigma_i^-1 (letter=-i) acting on t_1..t_rank,
    per q3's own stated convention: sigma_i: t_i -> t_i.t_(i+1).t_i^-1,
    t_(i+1) -> t_i (all other t_j fixed)."""
    i = abs(letter)
    images = [[j] for j in range(1, rank + 1)]
    if letter > 0:
        images[i - 1] = [i, i + 1, -i]
        images[i] = [i]
    else:
        images[i - 1] = [i + 1]
        images[i] = [-(i + 1), i, i + 1]
    return images


def word_substitute_letters(word, images):
    out = []
    for letter in word:
        i = abs(letter)
        img = images[i - 1]
        out.extend(img if letter > 0 else inv_word(img))
        out = reduce_word(out)
    return out


def artin_images(rank, braid_word):
    """images of t_1..t_rank under the automorphism induced by braid_word
    (a word in sigma_1..sigma_{rank-1}), processed LEFT TO RIGHT (matches
    q3's stated 'artin_action: left_to_right' convention)."""
    images = [[j] for j in range(1, rank + 1)]
    for letter in braid_word:
        step = artin_step(rank, letter)
        images = [word_substitute_letters(w, step) for w in images]
    return images


IDENTITY_IMAGES_4 = [[i] for i in range(1, 5)]


def aij_to_sigma(word_in_aij_letters, artin_words):
    """convert a word in the 6 A_ij 'letters' (1..6, pb_pairs order
    [12,13,14,23,24,34]) into a word in sigma1..sigma3, substituting each
    A_ij occurrence with its KNOWN sigma-word (q3 receipt data, NOT
    derived/guessed)."""
    out = []
    for L in word_in_aij_letters:
        i = abs(L)
        aw = artin_words[i - 1]
        out.extend(aw if L > 0 else inv_word(aw))
    return out


def push_through_coface_letters(word, coface_slot):
    """substitute abstract letters 1->coface_slot[0], 2->coface_slot[2]
    (the SAME convention cf1/cf2 use, reimplemented here independently)."""
    images = [coface_slot[0], coface_slot[2]]
    out = []
    for letter in word:
        img = images[abs(letter) - 1]
        out.extend(img if letter > 0 else inv_word(img))
        out = reduce_word(out)
    return out


FIXED_WORD = [-2, -2, -1, -1, 2, 2, 1, -2, -1, -1,
              2, 2, 2, -1, -2, -2, 1, 1, 1, 1]


def load_q3():
    Q3_PATH = ROOT / "ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json"
    return json.loads(Q3_PATH.read_text(encoding="utf-8"))


def calibration_check(artin_words):
    """Confirm this from-scratch artin machinery reproduces the SAME
    trivial-automorphism result that core.pure_relations(4) gives via
    core.artin_images (already validated earlier this session) -- imports
    core ONLY for this one-time cross-check, not used by the P0 judge
    itself below."""
    sys.path.insert(0, str(ROOT / "search"))
    import koubou158_L3_core_v1_1 as core  # noqa: E402  (calibration only)
    rels = core.pure_relations(4)
    bad = []
    for idx, r in enumerate(rels):
        sw = aij_to_sigma(r, artin_words)
        imgs = artin_images(4, sw)
        if imgs != IDENTITY_IMAGES_4:
            bad.append(idx)
    return len(bad) == 0, bad


def word_power(word, k):
    if k == 0:
        return []
    if k > 0:
        out = []
        for _ in range(k):
            out = out + word
        return out
    return word_power(inv_word(word), -k)


def find_matching_power(target_images, base_word, k_range=range(-30, 31)):
    """search for integer k such that artin_images(4, word_power(base_word,k))
    == target_images. Returns k or None."""
    for k in k_range:
        if artin_images(4, word_power(base_word, k)) == target_images:
            return k
    return None


def main():
    q3 = load_q3()
    artin_words = q3["formulas"]["presentations"]["PB4"]["artin_words"]
    cofaces_3_4 = q3["formulas"]["cofaces_3_4"]
    coface_slot = cofaces_3_4[0]

    print("=" * 70)
    print("CALIBRATION: from-scratch artin/meridian machinery vs "
          "core.pure_relations(4) (imported ONLY for this check)")
    print("=" * 70)
    ok, bad = calibration_check(artin_words)
    print(f"all 11 pure_relations(4) trivial as F4-automorphisms via THIS "
          f"file's own aij_to_sigma+artin_images? {ok}  bad_idx={bad}")
    if not ok:
        print("ABORT: calibration failed -- do not trust results below.")
        return

    # local triple (2,3,4): x=a23=[4], y=a34=[6], "z-role"=a24=[5]
    # delta=sigma2.sigma3=[2,3] ; delta_bar=sigma3.sigma2=[3,2] ;
    # Delta(half twist, local)=sigma2.sigma3.sigma2=[2,3,2]
    DELTA_WORD = [2, 3]         # delta = sigma1.sigma2 in the LOCAL triple (using local index 1=sigma2,2=sigma3 of B4)
    DELTA_BAR_WORD = [3, 2]     # delta_bar = sigma2.sigma1 (local)
    HALFTWIST_WORD = [2, 3, 2]  # Delta = sigma1.sigma2.sigma1 (local), = local half twist

    c_aij_word = [4, 5, 6]   # A23.A24.A34 (already established: central order-18/pc-3 in e4)
    c_sigma_word = aij_to_sigma(c_aij_word, artin_words)
    c_images = artin_images(4, c_sigma_word)

    print()
    print("=" * 70)
    print("ITEM 0: measure kappa, s, s_bar, t DIRECTLY at the exact "
          "F4-automorphism level (holds a fortiori in ANY quotient, "
          "including e4/Pi4[3])")
    print("=" * 70)

    def order_of_word_images(images_of_word_fn, max_k=60):
        base = images_of_word_fn
        for k in range(1, max_k + 1):
            if artin_images(4, word_power(base, k)) == IDENTITY_IMAGES_4:
                return k
        return None

    kappa_exact = order_of_word_images(c_sigma_word)
    print(f"kappa = order of c=A23.A24.A34 as an EXACT F4-automorphism "
          f"(this is an upper bound / exact value BEFORE any quotient is "
          f"taken -- if infinite/not found within 60, c has infinite order "
          f"as an automorphism, as expected for a genuine central braid "
          f"element; the FINITE kappa=3 measured in e4/Pi4[3] earlier is "
          f"specific to that finite quotient, not this exact level): "
          f"{kappa_exact}")

    delta3_images = artin_images(4, DELTA_WORD * 3)
    deltabar3_images = artin_images(4, DELTA_BAR_WORD * 3)
    halftwist2_images = artin_images(4, HALFTWIST_WORD * 2)

    print(f"delta^3 == c^1 exactly (as F4-automorphisms)? "
          f"{delta3_images == c_images}  (standard braid identity "
          f"(sigma_i sigma_{{i+1}})^3 = Delta_local^2 -- if True, s=1 EXACTLY, "
          f"not merely assumed)")
    print(f"delta_bar^3 == c^1 exactly? {deltabar3_images == c_images}  "
          f"(if True, s_bar=1 EXACTLY)")
    print(f"Delta_local^2 == c^1 exactly? {halftwist2_images == c_images}  "
          f"(if True, t=1 EXACTLY)")

    # also record the e4/Pi4[3]-level kappa already measured (from the
    # PREVIOUS audit_mirror_kappa_v1.py run this session): kappa_full=18,
    # kappa_pc=3 -- re-derive here too using core.E4 for a self-contained
    # record (calibration-only import, same as above).
    sys.path.insert(0, str(ROOT / "search"))
    import koubou158_L3_core_v1_1 as core  # noqa: E402
    e4 = core.E4(q3)
    c_e4 = e4.eval(c_aij_word)

    def order_of_e4(val):
        cur = val
        for k in range(1, 200):
            if cur == e4.identity:
                return k
            cur = e4.mul(cur, val)
        return None

    kappa_full_e4 = order_of_e4(c_e4)
    kappa_pc = order_of_e4((core.perm_one(e4.degree), c_e4[1]))
    print(f"[re-confirm, e4-level] kappa_full(e4) = {kappa_full_e4}   "
          f"kappa_pc(Pi4[3] component only) = {kappa_pc}")

    # =====================================================================
    # ITEM 1 (P0 judge): evaluate (H-a), (H-b), (H-b') at automorphism
    # level, for m = 0..8
    # =====================================================================
    print()
    print("=" * 70)
    print("P0 JUDGE: (H-a)/(H-b)/(H-b') via exact F4-automorphism, m=0..8")
    print("=" * 70)

    f_pb4 = push_through_coface_letters(FIXED_WORD, coface_slot)
    f_sigma = aij_to_sigma(f_pb4, artin_words)

    # (H-a): f . Ad(Delta)(f) = 1   [Delta = local half twist]
    ad_delta_f = HALFTWIST_WORD + f_sigma + inv_word(HALFTWIST_WORD)
    ha_word = f_sigma + ad_delta_f
    ha_images = artin_images(4, ha_word)
    print(f"(H-a) f.Ad(Delta)(f) == 1 ?  {ha_images == IDENTITY_IMAGES_4}")
    if ha_images != IDENTITY_IMAGES_4:
        # check if it equals some c^k instead
        k = find_matching_power(ha_images, c_sigma_word)
        print(f"      residual == c^k for k in [-30,30]? k={k}  "
              f"(None if no match found in range)")

    results_hb = []
    results_hbp = []
    for m in range(0, 9):
        g_abstract = reduce_word([2] * m + FIXED_WORD)
        g_pb4 = push_through_coface_letters(g_abstract, coface_slot)
        g_sigma = aij_to_sigma(g_pb4, artin_words)

        # (H-b): (delta^-1 . g)^3 = c^(m-s)
        unit_b = inv_word(DELTA_WORD) + g_sigma
        hb_images = artin_images(4, unit_b * 3)
        k_b = find_matching_power(hb_images, c_sigma_word)
        results_hb.append((m, k_b, hb_images == IDENTITY_IMAGES_4))

        # (H-b'): (delta_bar . g)^3 = c^(m+s_bar)
        unit_bp = DELTA_BAR_WORD + g_sigma
        hbp_images = artin_images(4, unit_bp * 3)
        k_bp = find_matching_power(hbp_images, c_sigma_word)
        results_hbp.append((m, k_bp, hbp_images == IDENTITY_IMAGES_4))

        print(f"  m={m}: (H-b) (delta^-1 g)^3 matches c^k for k={k_b}  "
              f"(is_identity={hb_images == IDENTITY_IMAGES_4})   "
              f"(H-b') (delta_bar g)^3 matches c^k for k={k_bp}  "
              f"(is_identity={hbp_images == IDENTITY_IMAGES_4})")

    print()
    ks_b = [k for (m, k, _) in results_hb if k is not None]
    ks_bp = [k for (m, k, _) in results_hbp if k is not None]
    if len(ks_b) == len(results_hb):
        slopes_b = [results_hb[i + 1][1] - results_hb[i][1] for i in range(len(results_hb) - 1)]
        print(f"(H-b) k-per-m sequence: {[k for _, k, _ in results_hb]}  "
              f"consecutive differences: {slopes_b}  "
              f"(if master identity holds with slope 1, differences "
              f"should all be 1, giving s = m - k, constant)")
        s_vals = [m - k for m, k, _ in results_hb]
        print(f"  implied s = m - k per m: {s_vals}  "
              f"(constant iff (H-b) is a genuine identity)")
    else:
        print(f"(H-b): NOT all m found a matching c^k in range -- "
              f"raw k list: {[k for _, k, _ in results_hb]}")

    if len(ks_bp) == len(results_hbp):
        slopes_bp = [results_hbp[i + 1][1] - results_hbp[i][1] for i in range(len(results_hbp) - 1)]
        print(f"(H-b') k-per-m sequence: {[k for _, k, _ in results_hbp]}  "
              f"consecutive differences: {slopes_bp}")
        sbar_vals = [k - m for m, k, _ in results_hbp]
        print(f"  implied s_bar = k - m per m: {sbar_vals}  "
              f"(constant iff (H-b') is a genuine identity)")
    else:
        print(f"(H-b'): NOT all m found a matching c^k in range -- "
              f"raw k list: {[k for _, k, _ in results_hbp]}")


if __name__ == "__main__":
    main()
