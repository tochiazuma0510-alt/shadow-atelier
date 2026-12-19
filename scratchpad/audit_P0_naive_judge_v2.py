"""audit_P0_naive_judge_v2.py

P0 = most-naive independent judge, corrected design (v1's flaw: testing
identities at the EXACT F4-automorphism level is over-strong -- Delta^2
acts on F4 as conjugation by a nontrivial boundary word, which has
genuinely INFINITE order as a free-group automorphism, so no finite
kappa/power-match can ever be found there; the master identity is a
statement about the TARGET FINITE QUOTIENT, not the free group).

v2 evaluates directly IN THE FINITE QUOTIENT e4 (Q4 x Pi4[3]), by first
deriving -- via brute-force meridian-action matching (NOT memorized
formulas, NOT looked up in a book) -- the EXACT substitution table for
how each braid generator sigma_k (k=1,2,3, both signs) conjugates each of
the 6 pure-braid generators A_12..A_34, using ONLY:
  - q3["formulas"]["presentations"]["PB4"]["artin_words"] (given data:
    each A_ij AS a sigma-word)
  - a from-scratch reimplementation of the artin/meridian action (NOT
    core.artin_step/artin_images -- copied fresh here for independence)
  - brute-force search over single-generator / length-2 / conjugate
    (g,h,-g) candidate words, comparing MERIDIAN actions (F4 level,
    exact, decidable) until a match is found -- this derives Ad(sigma_k)
    on the 6-letter alphabet COMPUTATIONALLY, not from a textbook formula.

Once this table exists, Ad(u) for ANY product/inverse of sigma_k's can be
applied directly to ANY word in the 6 A_ij letters, and the result
evaluated in core.E4 (imported ONLY as the generic, already-validated
group-multiplication engine -- pure_relations(4) already confirmed core.E4
satisfies the full PB4 presentation exactly; this file does NOT use
core.fox_gradient/project_to_pi/E4-closed-form helpers, cf1, or cf2 --
those are the "closed-form pipeline" excluded by instruction).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "search"))
import koubou158_L3_core_v1_1 as core  # noqa: E402  (generic group engine only)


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
    images = [[j] for j in range(1, rank + 1)]
    for letter in braid_word:
        step = artin_step(rank, letter)
        images = [word_substitute_letters(w, step) for w in images]
    return images


IDENTITY_IMAGES_4 = [[i] for i in range(1, 5)]


def aij_to_sigma(word_in_aij_letters, artin_words):
    out = []
    for L in word_in_aij_letters:
        i = abs(L)
        aw = artin_words[i - 1]
        out.extend(aw if L > 0 else inv_word(aw))
    return out


def push_through_coface_letters(word, coface_slot):
    images = [coface_slot[0], coface_slot[2]]
    out = []
    for letter in word:
        img = images[abs(letter) - 1]
        out.extend(img if letter > 0 else inv_word(img))
        out = reduce_word(out)
    return out


FIXED_WORD = [-2, -2, -1, -1, 2, 2, 1, -2, -1, -1,
              2, 2, 2, -1, -2, -2, 1, 1, 1, 1]
PAIRS = [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]


def load_q3():
    Q3_PATH = ROOT / "ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json"
    return json.loads(Q3_PATH.read_text(encoding="utf-8"))


# =====================================================================
# derive Ad(sigma_k) on the 6-letter A_ij alphabet, by brute-force
# meridian-action matching (computed, not looked up)
# =====================================================================
def derive_aij_conjugation_table(artin_words):
    def meridian_action(aij_word):
        return artin_images(4, aij_to_sigma(aij_word, artin_words))

    single_actions = {}
    for idx in range(1, 7):
        single_actions[idx] = meridian_action([idx])
        single_actions[-idx] = meridian_action([-idx])
    letters = list(range(1, 7)) + list(range(-1, -7, -1))

    def find_word_for_action(target):
        for g, act in single_actions.items():
            if act == target:
                return [g]
        for g in letters:
            for h in letters:
                if meridian_action([g, h]) == target:
                    return [g, h]
        for g in letters:
            for h in letters:
                if meridian_action([g, h, -g]) == target:
                    return [g, h, -g]
        return None

    table = {}
    for k in (1, 2, 3, -1, -2, -3):
        row = []
        for idx in range(1, 7):
            aw = artin_words[idx - 1]
            conj_sigma_word = [k] + aw + [-k]
            target = artin_images(4, conj_sigma_word)
            w = find_word_for_action(target)
            core.require(w is not None, f"no match found for Ad(sigma{k})(A_{PAIRS[idx-1]})")
            row.append(w)
        table[k] = row
    return table


def aij_automorphism_images(braid_word, table):
    """images of the 6 A_ij generators under the automorphism induced by
    braid_word (word in sigma1..sigma3, both signs), composed left to
    right (mirrors artin_images's convention)."""
    images = [[i] for i in range(1, 7)]
    for letter in braid_word:
        step = table[letter]
        images = [word_substitute_letters(w, step) for w in images]
    return images


def apply_automorphism(word, images):
    return word_substitute_letters(word, images)


def main():
    q3 = load_q3()
    artin_words = q3["formulas"]["presentations"]["PB4"]["artin_words"]
    coface_slot = q3["formulas"]["cofaces_3_4"][0]

    print("=" * 70)
    print("DERIVE Ad(sigma_k) table on 6-letter A_ij alphabet "
          "(brute-force meridian matching)")
    print("=" * 70)
    table = derive_aij_conjugation_table(artin_words)
    for k in (1, 2, 3, -1, -2, -3):
        print(f"  Ad(sigma{k}): {table[k]}")

    # round-trip sanity: Ad(sigma_k) then Ad(sigma_-k) should be identity
    ident6 = [[i] for i in range(1, 7)]
    for k in (1, 2, 3):
        combo = aij_automorphism_images([k, -k], table)
        print(f"  round-trip Ad(sigma{k}) then Ad(sigma{-k}) == identity? {combo == ident6}")

    print()
    print("=" * 70)
    print("CALIBRATION: pure_relations(4) (11 relations) held as EXACT "
          "automorphism identities via THIS file's aij_to_sigma+"
          "artin_images (already confirmed earlier this session, "
          "re-confirmed here fresh)")
    print("=" * 70)
    rels = core.pure_relations(4)
    bad = [idx for idx, r in enumerate(rels)
           if artin_images(4, aij_to_sigma(r, artin_words)) != IDENTITY_IMAGES_4]
    print(f"  all trivial? {len(bad) == 0}  bad={bad}")

    e4 = core.E4(q3)

    def order_of(val):
        cur = val
        for kk in range(1, 200):
            if cur == e4.identity:
                return kk
            cur = e4.mul(cur, val)
        return None

    def find_power_e4(target_val, base_val, k_range=range(-40, 41)):
        for kk in k_range:
            if kk >= 0:
                cur = e4.identity
                for _ in range(kk):
                    cur = e4.mul(cur, base_val)
            else:
                inv_base = e4.inverse(base_val)
                cur = e4.identity
                for _ in range(-kk):
                    cur = e4.mul(cur, inv_base)
            if cur == target_val:
                return kk
        return None

    print()
    print("=" * 70)
    print("ITEM 0: measure kappa, s, s_bar, t IN THE TARGET QUOTIENT e4 "
          "(both full e4 and Pi4[3]-only), using the DERIVED Ad(sigma_k) "
          "table (no z, no tau, no cf1/cf2)")
    print("=" * 70)

    # local (2,3,4) triple: A23=gen4, A24=gen5, A34=gen6; local sigma
    # generators are B4's sigma2, sigma3
    c_aij_word = [4, 5, 6]
    c_val = e4.eval(c_aij_word)
    kappa_full = order_of(c_val)
    kappa_pc = order_of((core.perm_one(e4.degree), c_val[1]))
    print(f"c = A23.A24.A34 :  kappa_full(e4) = {kappa_full}   "
          f"kappa_pc(Pi4[3]) = {kappa_pc}")

    DELTA_WORD = [2, 3]        # delta = sigma2.sigma3 (local)
    DELTA_BAR_WORD = [3, 2]    # delta_bar = sigma3.sigma2 (local)
    HALFTWIST_WORD = [2, 3, 2]  # Delta = sigma2.sigma3.sigma2 (local)

    def word_to_e4_val(braid_word_of_sigmas_conjugating_nothing):
        # for u itself (delta, delta_bar, Delta) being tested for u^3=c^s
        # etc: these are elements of B4, not P4 in general (delta has a
        # nontrivial induced permutation on strands) UNLESS raised to the
        # appropriate power. We test delta^3, delta_bar^3, Delta^2
        # (all provably pure -- delta/delta_bar induce a 3-cycle on
        # strands 2,3,4, order 3; Delta induces a transposition, order 2)
        # by computing THEIR OWN meridian action first (exact, always
        # valid) and then, if pure, IDENTIFYING which A_ij-word they
        # equal via the SAME brute-force matching used for the
        # conjugation table (single/product/conjugate forms), THEN
        # evaluating that identified A_ij-word in e4.
        pass

    def identify_pure_braid_as_aij_word(sigma_word, artin_words, max_search_len=3):
        target = artin_images(4, sigma_word)
        if target == IDENTITY_IMAGES_4:
            return []
        # try the 6 generators and their powers/products up to max_search_len
        letters6 = list(range(1, 7)) + list(range(-1, -7, -1))

        def maction(w):
            return artin_images(4, aij_to_sigma(w, artin_words))
        for a in letters6:
            if maction([a]) == target:
                return [a]
        for a in letters6:
            for b in letters6:
                if maction([a, b]) == target:
                    return [a, b]
        for a in letters6:
            for b in letters6:
                for cc in letters6:
                    if maction([a, b, cc]) == target:
                        return [a, b, cc]
        return None

    for label, w, expect_pure_power in (("delta^3", DELTA_WORD * 3, True),
                                       ("delta_bar^3", DELTA_BAR_WORD * 3, True),
                                       ("Delta^2", HALFTWIST_WORD * 2, True)):
        aij_w = identify_pure_braid_as_aij_word(w, artin_words)
        print(f"  {label}: identified as A_ij-word {aij_w}")
        if aij_w is not None:
            val = e4.eval(aij_w)
            k = find_power_e4(val, c_val)
            print(f"    e4-value matches c^k for k={k}")

    print()
    print("=" * 70)
    print("P0 JUDGE (in e4): (H-a)/(H-b)/(H-b') for m=0..8")
    print("=" * 70)

    f_pb4 = push_through_coface_letters(FIXED_WORD, coface_slot)

    # (H-a): f . Ad(Delta)(f) = 1
    delta_half_images = aij_automorphism_images(HALFTWIST_WORD, table)
    ad_delta_f = apply_automorphism(f_pb4, delta_half_images)
    ha_word = f_pb4 + ad_delta_f
    ha_val = e4.eval(ha_word)
    print(f"(H-a) f.Ad(Delta)(f) == identity in e4? {ha_val == e4.identity}")
    if ha_val != e4.identity:
        k = find_power_e4(ha_val, c_val)
        print(f"      residual == c^k in e4 for k={k}")
        k_pc = find_power_e4((core.perm_one(e4.degree), ha_val[1]), (core.perm_one(e4.degree), c_val[1]))
        print(f"      residual(pc-only) == c^k(pc-only) for k={k_pc}")

    delta_images = aij_automorphism_images(DELTA_WORD, table)
    delta_inv_images = aij_automorphism_images(inv_word(DELTA_WORD), table)
    delta_bar_images = aij_automorphism_images(DELTA_BAR_WORD, table)

    results_hb, results_hbp = [], []
    for m in range(0, 9):
        g_abstract = reduce_word([2] * m + FIXED_WORD)
        g_pb4 = push_through_coface_letters(g_abstract, coface_slot)

        # (H-b): (delta^-1 . g)^3 = c^(m-s)
        # delta^-1 acts by conjugation is NOT what's needed here -- this
        # predicate is delta^-1 MULTIPLIED by g (a genuine B4 product,
        # not a conjugation), so we cannot stay purely in the A_ij
        # alphabet naively (delta^-1 is not pure). Compute at sigma-word
        # level: combined = delta^-1_sigma + g_as_sigma, cubed, then
        # IDENTIFY the resulting (necessarily pure, since delta^3 is pure
        # and g is pure -- overall permutation order divides 3) braid as
        # an A_ij-word via the SAME brute-force matcher, then evaluate in e4.
        g_sigma = aij_to_sigma(g_pb4, artin_words)
        unit_b = inv_word(DELTA_WORD) + g_sigma
        cubed_b = unit_b + unit_b + unit_b
        aij_w_b = identify_pure_braid_as_aij_word(cubed_b, artin_words)
        if aij_w_b is None:
            results_hb.append((m, None, None))
        else:
            val_b = e4.eval(aij_w_b)
            k_b = find_power_e4(val_b, c_val)
            results_hb.append((m, k_b, val_b == e4.identity))

        unit_bp = DELTA_BAR_WORD + g_sigma
        cubed_bp = unit_bp + unit_bp + unit_bp
        aij_w_bp = identify_pure_braid_as_aij_word(cubed_bp, artin_words)
        if aij_w_bp is None:
            results_hbp.append((m, None, None))
        else:
            val_bp = e4.eval(aij_w_bp)
            k_bp = find_power_e4(val_bp, c_val)
            results_hbp.append((m, k_bp, val_bp == e4.identity))

        print(f"  m={m}: (H-b) k={results_hb[-1][1]} (identity={results_hb[-1][2]})   "
              f"(H-b') k={results_hbp[-1][1]} (identity={results_hbp[-1][2]})")

    print()
    print("RAW (H-b) (m,k,is_identity):", results_hb)
    print("RAW (H-b') (m,k,is_identity):", results_hbp)


if __name__ == "__main__":
    main()
