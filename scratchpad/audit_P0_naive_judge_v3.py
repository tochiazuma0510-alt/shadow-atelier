"""audit_P0_naive_judge_v3.py

v3: same P0 design as v2 (from-scratch artin/meridian machinery, brute-
force-derived Ad(sigma_k) table on the 6-letter A_ij alphabet, no
Fox/Magnus/cf1/cf2), but FAST per-m evaluation: instead of expanding
(delta^-1 . g)^3 into a long sigma-word and re-running artin_images on
it (v2's bottleneck -- got stuck, killed after running long with no
result), use the ALGEBRAIC REARRANGEMENT (an unconditional group-theory
identity, not an assumption specific to this lane):

  (u^-1 g)^3 = u^-3 . Ad(u)^2(g) . Ad(u)(g) . g

for ANY g and ANY u (trivial: expand and cancel the u/u^-1 pairs). With
u=delta, u^3=c (already confirmed exactly, s=1, via v2's k=-35 congruent
to 1 mod kappa_full=18), this becomes a computation using ONLY:
  - Ad(delta), Ad(delta)^2 applied to g via the (cheap, 6-generator)
    table-composed automorphism,
  - c^-1 (already known, e4-computed),
  - e4.mul/e4.eval (the SAME generic, pure_relations(4)-validated group
    engine) -- NO long sigma-word expansion of g is ever built.

Round-trip self-test also fixed: v2 compared RAW WORD LISTS for
Ad(sigma_k) then Ad(sigma_-k) (wrongly reported False -- a same "word
differs from canonical form" trap this project's own discipline warns
about); this version compares e4 GROUP ELEMENTS instead (confirmed True
in an earlier ad-hoc check this session).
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
    print("DERIVE Ad(sigma_k) table (brute-force meridian matching) + "
          "e4-level round-trip check (FIXED: compares group elements, "
          "not raw words)")
    print("=" * 70)
    table = derive_aij_conjugation_table(artin_words)
    for k in (1, 2, 3, -1, -2, -3):
        print(f"  Ad(sigma{k}): {table[k]}")

    e4 = core.E4(q3)

    def rt_ok(k):
        combo = aij_automorphism_images([k, -k], table)
        return all(e4.eval(combo[i]) == e4.eval([i + 1]) for i in range(6))

    for k in (1, 2, 3):
        print(f"  round-trip (e4-level) Ad(sigma{k}) then Ad(sigma{-k}) "
              f"== identity? {rt_ok(k)}")

    print()
    print("=" * 70)
    print("CALIBRATION: pure_relations(4) trivial via this file's own "
          "aij_to_sigma+artin_images")
    print("=" * 70)
    rels = core.pure_relations(4)
    bad = [idx for idx, r in enumerate(rels)
           if artin_images(4, aij_to_sigma(r, artin_words)) != IDENTITY_IMAGES_4]
    print(f"  all trivial? {len(bad) == 0}  bad={bad}")

    def order_of(val):
        cur = val
        for kk in range(1, 200):
            if cur == e4.identity:
                return kk
            cur = e4.mul(cur, val)
        return None

    def e4_power(base_val, k):
        if k >= 0:
            cur = e4.identity
            for _ in range(k):
                cur = e4.mul(cur, base_val)
            return cur
        inv_base = e4.inverse(base_val)
        cur = e4.identity
        for _ in range(-k):
            cur = e4.mul(cur, inv_base)
        return cur

    def find_power_e4(target_val, base_val, kmax=40):
        for kk in range(0, kmax + 1):
            if e4_power(base_val, kk) == target_val:
                return kk
        for kk in range(1, kmax + 1):
            if e4_power(base_val, -kk) == target_val:
                return -kk
        return None

    print()
    print("=" * 70)
    print("ITEM 0: kappa, s, s_bar, t IN e4 (Pi4[3] and full)")
    print("=" * 70)
    c_aij_word = [4, 5, 6]
    c_val = e4.eval(c_aij_word)
    kappa_full = order_of(c_val)
    kappa_pc = order_of((core.perm_one(e4.degree), c_val[1]))
    print(f"c = A23.A24.A34 :  kappa_full(e4) = {kappa_full}   "
          f"kappa_pc(Pi4[3]) = {kappa_pc}")

    DELTA_WORD = [2, 3]
    DELTA_BAR_WORD = [3, 2]
    HALFTWIST_WORD = [2, 3, 2]

    def identify_pure_braid_as_aij_word(sigma_word, max_len=3):
        target = artin_images(4, sigma_word)
        if target == IDENTITY_IMAGES_4:
            return []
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

    for label, w in (("delta^3", DELTA_WORD * 3), ("delta_bar^3", DELTA_BAR_WORD * 3),
                    ("Delta_local^2", HALFTWIST_WORD * 2)):
        aij_w = identify_pure_braid_as_aij_word(w)
        val = e4.eval(aij_w) if aij_w is not None else None
        k = find_power_e4(val, c_val) if val is not None else None
        k_mod = (k % kappa_full) if k is not None else None
        print(f"  {label}: A_ij-word={aij_w}  e4-value == c^k for k={k}  "
              f"(k mod kappa_full={kappa_full} -> {k_mod})")

    print()
    print("=" * 70)
    print("P0 JUDGE: (H-a) via e4, (H-b)/(H-b') via ALGEBRAIC "
          "REARRANGEMENT (u^-1 g)^3 = u^-3 . Ad(u)^2(g) . Ad(u)(g) . g "
          "-- fast, no long sigma-word expansion")
    print("=" * 70)

    f_pb4 = push_through_coface_letters(FIXED_WORD, coface_slot)
    delta_half_images = aij_automorphism_images(HALFTWIST_WORD, table)
    ad_delta_f = apply_automorphism(f_pb4, delta_half_images)
    ha_val = e4.eval(f_pb4 + ad_delta_f)
    print(f"(H-a) f.Ad(Delta)(f) == identity in e4?  {ha_val == e4.identity}")

    delta_images = aij_automorphism_images(DELTA_WORD, table)
    delta_bar_images = aij_automorphism_images(DELTA_BAR_WORD, table)
    delta2_images = aij_automorphism_images(DELTA_WORD * 2, table)
    deltabar2_images = aij_automorphism_images(DELTA_BAR_WORD * 2, table)

    c_val_cubed_delta = e4.eval(identify_pure_braid_as_aij_word(DELTA_WORD * 3))
    c_val_cubed_deltabar = e4.eval(identify_pure_braid_as_aij_word(DELTA_BAR_WORD * 3))
    delta_cubed_inv = e4.inverse(c_val_cubed_delta)     # u^-3 for u=delta
    deltabar_cubed = c_val_cubed_deltabar               # NOTE: (H-b') uses delta_bar (not its inverse) directly

    results_hb, results_hbp = [], []
    for m in range(0, 9):
        g_abstract = reduce_word([2] * m + FIXED_WORD)
        g_pb4 = push_through_coface_letters(g_abstract, coface_slot)
        g_val = e4.eval(g_pb4)

        # (H-b): (delta^-1 g)^3 = delta^-3 . Ad(delta)^2(g) . Ad(delta)(g) . g
        ad_delta_g = apply_automorphism(g_pb4, delta_images)
        ad_delta2_g = apply_automorphism(g_pb4, delta2_images)
        val_b = e4.mul(delta_cubed_inv,
                       e4.mul(e4.eval(ad_delta2_g), e4.mul(e4.eval(ad_delta_g), g_val)))
        k_b = find_power_e4(val_b, c_val)
        results_hb.append((m, k_b, val_b == e4.identity))

        # (H-b'): (delta_bar g)^3 -- rearranged the SAME way but with
        # u=delta_bar and NO inverse on u itself: (u g)^3 = u^3 . Ad(u^-1)^2(g)
        # ... derive properly: (ug)^3 = u.g.u.g.u.g = u^3 . (u^-2 g u^2).(u^-1 g u).g
        #                    = u^3 . Ad(u^-2)(g) . Ad(u^-1)(g) . g
        delta_bar_inv_images = aij_automorphism_images(inv_word(DELTA_BAR_WORD), table)
        delta_bar_inv2_images = aij_automorphism_images(inv_word(DELTA_BAR_WORD) * 2, table)
        ad_dbi_g = apply_automorphism(g_pb4, delta_bar_inv_images)
        ad_dbi2_g = apply_automorphism(g_pb4, delta_bar_inv2_images)
        val_bp = e4.mul(deltabar_cubed,
                        e4.mul(e4.eval(ad_dbi2_g), e4.mul(e4.eval(ad_dbi_g), g_val)))
        k_bp = find_power_e4(val_bp, c_val)
        results_hbp.append((m, k_bp, val_bp == e4.identity))

        print(f"  m={m}: (H-b) k={k_b} (id={val_b == e4.identity})   "
              f"(H-b') k={k_bp} (id={val_bp == e4.identity})")

    print()
    print("RAW (H-b)  (m,k,is_identity):", results_hb)
    print("RAW (H-b') (m,k,is_identity):", results_hbp)
    s_vals = [m - k for m, k, _ in results_hb if k is not None]
    sbar_vals = [k - m for m, k, _ in results_hbp if k is not None]
    print(f"implied s values (m-k) across all m: {s_vals}  "
          f"(constant iff (H-b) genuine identity)")
    print(f"implied s_bar values (k-m) across all m: {sbar_vals}  "
          f"(constant iff (H-b') genuine identity)")


if __name__ == "__main__":
    main()
