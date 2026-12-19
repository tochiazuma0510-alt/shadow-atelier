"""koubou158_completeness_d1_python_v1.py

Task 3 (D1) redo per commander correction (2026-08-22 followup #2):
the direction was backwards -- Pfp's relators must be checked in Phat
(which has a PC-1 normal form / solvable word problem), not the other way
around. This module implements Steps 1-4 of the mathematician-confirmed
route, entirely in Python (no GAP needed for this part; GAP is only
needed if Step 1's theta'-triangle values ever need recomputing, which
they do not here -- they are transcribed verbatim from the already-
completed GAP session, search/koubou158_completeness_d1_v1.g output).

Step 1: invert theta' 's triangular structure (free reduction only) to get
        v_k(a): F_k expressed as a word in a_ij. Verify by substituting
        back into theta'(a_ij) and confirming it free-reduces to the bare
        generator F_k.
Step 2: build 17 words in a_ij: Pfp's 11 relators (F_k -> v_k(a)) plus 6
        closure words a_i^-1 * w_i(v(a)), w_i = theta'(a_i).
Step 3: free-reduce all 17; report which vanish for free.
Step 4: for any residue, reduce via Phat's PC-1 normal form (semidirect-
        product push-rewrite using relations 1-11 as rewrite rules in both
        directions -- a bounded, non-deterministic greedy search, since
        the exact canonical push-direction convention is secondary to
        just finding SOME reduction to the identity). Self-tested first
        on Phat's own 11 relators (must reduce to empty, 11/11) before use
        on the Step 3 residue.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

SEEDSPAN_MODULE = ROOT / "search" / "d972_b345_seedspan_triple4_v1.py"


def load_seedspan():
    spec = importlib.util.spec_from_file_location("_koubou158_d1_seedspan", SEEDSPAN_MODULE)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


ss = load_seedspan()
reduce_word = ss.reduce_word
inv_word = ss.inv_word


# a-index convention throughout this task: 1=a12, 2=a13, 3=a14, 4=a23,
# 5=a24, 6=a34 (pairs(4) order, matches pure_relations(4) generator
# numbering used in every other script this session).

# theta'(a_ij) as words over F1..F6 (index 1..6), transcribed verbatim
# from the GAP session (search/koubou158_completeness_d1_v1.g output):
#   theta_a12 = F1^-1        theta_a23 = F2^-1        theta_a34 = F3^-1
#   theta_a13 = F1*F2*F4^-1*F2^-1*F1^-1
#   theta_a24 = F2*F3*F5^-1*F3^-1*F2^-1
#   theta_a14 = F1*F2*F4*F2^-1*F3*F5*F6^-1*F5^-1*F3^-1*F2*F4^-1*F2^-1*F1^-1
THETA_PRIME = {
    1: [-1],
    4: [-2],
    6: [-3],
    2: [1, 2, -4, -2, -1],
    5: [2, 3, -5, -3, -2],
    3: [1, 2, 4, -2, 3, 5, -6, -5, -3, 2, -4, -2, -1],
}

for _k, _w in THETA_PRIME.items():
    assert reduce_word(_w) == _w, (_k, _w)

# Pfp's 11 relators as signed-letter words over F1..F6 (index 1..6),
# transcribed verbatim from search/koubou158_completeness_tzcheck2_v1.g
# output (Pfp = Image(IsomorphismFpGroup(P)), P = Kernel(B4->S4)):
#  1: F3*F1*F3^-1*F1^-1
#  2: F6*F2^-1*F6^-1*F2
#  3: F4*F1*F4^-1*F2^-1*F1^-1*F2
#  4: F5*F2*F3*F5^-1*F3^-1*F2^-1
#  5: F6*F4*F3*F6^-1*F3^-1*F4^-1
#  6: F5*F6*F1*F6^-1*F5^-1*F1^-1
#  7: F2*F4*F2^-1*F1^-1*F4^-1*F1
#  8: F3*F5*F2*F5^-1*F3^-1*F2^-1
#  9: F6*F1*F5^-1*F1^-1*F6^-1*F5
# 10: F6*F4*F6^-1*F3^-1*F4^-1*F3
# 11: F2^-1*F5^-1*F2*F4*F2^-1*F5*F2*F4^-1
PFP_RELATORS = [
    [3, 1, -3, -1],
    [6, -2, -6, 2],
    [4, 1, -4, -2, -1, 2],
    [5, 2, 3, -5, -3, -2],
    [6, 4, 3, -6, -3, -4],
    [5, 6, 1, -6, -5, -1],
    [2, 4, -2, -1, -4, 1],
    [3, 5, 2, -5, -3, -2],
    [6, 1, -5, -1, -6, 5],
    [6, 4, -6, -3, -4, 3],
    [-2, -5, 2, 4, -2, 5, 2, -4],
]
for _r in PFP_RELATORS:
    assert reduce_word(_r) == _r, _r

# Phat's own 11 relators, over a-indices 1..6 (r_i, from
# search/koubou158_completeness_v2_g11g12_v1.g / probe1.g, identical data
# throughout the session):
PHAT_RELATORS = [
    [-1, 2, 1, 2, 4, -2, -4, -2],
    [-1, 4, 1, 2, -4, -2],
    [-1, 3, 1, 3, 5, -3, -5, -3],
    [-1, 5, 1, 3, -5, -3],
    [-1, 6, 1, -6],
    [-2, 3, 2, 3, 6, -3, -6, -3],
    [-2, 5, 2, 3, 6, -3, -6, -5, 6, 3, -6, -3],
    [-2, 6, 2, 3, -6, -3],
    [-4, 3, 4, -3],
    [-4, 5, 4, 5, 6, -5, -6, -5],
    [-4, 6, 4, 5, -6, -5],
]


def substitute(word: list[int], images: dict[int, list[int]]) -> list[int]:
    """Substitute each letter (by absolute index) with images[idx] (or its
    inverse for a negative letter), freely reducing the running word after
    every insertion (matches seedspan.word_substitute's own convention)."""
    out: list[int] = []
    for letter in word:
        idx = abs(letter)
        img = images[idx]
        out.extend(img if letter > 0 else inv_word(img))
        out = reduce_word(out)
    return out


# ---------------------------------------------------------------------
# Step 1: invert theta' 's triangular structure.
# ---------------------------------------------------------------------

def conjugate(prefix: list[int], inner: list[int]) -> list[int]:
    """prefix * inner * prefix^-1, freely reduced."""
    return reduce_word(prefix + inner + inv_word(prefix))


def derive_v() -> dict[int, list[int]]:
    v: dict[int, list[int]] = {}
    # F1 <- a12^-1 (theta'(a12) = F1^-1 => F1 = theta'(a12)^-1, formally a12)
    v[1] = [-1]
    # F2 <- a23^-1
    v[2] = [-4]
    # F3 <- a34^-1
    v[3] = [-6]
    # F4: theta'(a13) = F1 F2 F4^-1 F2^-1 F1^-1 = prefix * F4^-1 * prefix^-1,
    # prefix = F1 F2 (as F-word); F4 = prefix^-1 * theta'(a13)^-1 * prefix,
    # v4(a) = prefix(v)^-1 * a13^-1 * prefix(v)
    prefix4 = reduce_word(v[1] + v[2])
    v[4] = conjugate(inv_word(prefix4), [-2])
    # F5: theta'(a24) = F2 F3 F5^-1 F3^-1 F2^-1 = prefix * F5^-1 * prefix^-1,
    # prefix = F2 F3
    prefix5 = reduce_word(v[2] + v[3])
    v[5] = conjugate(inv_word(prefix5), [-5])
    # F6: theta'(a14) = C * F6^-1 * C^-1, C = F1 F2 F4 F2^-1 F3 F5 (as F-word)
    # v6(a) = C(v)^-1 * a14^-1 * C(v), C(v) = v1 v2 v4 v2^-1 v3 v5
    c_v = reduce_word(v[1] + v[2] + v[4] + inv_word(v[2]) + v[3] + v[5])
    v[6] = conjugate(inv_word(c_v), [-3])
    return v


def verify_v(v: dict[int, list[int]]) -> dict[int, dict[str, Any]]:
    """theta'(v_k(a)) must free-reduce to the bare generator F_k, for
    k=1..6 -- this is the 'a_ij generate U' constructive verification
    (word-problem-free, pure free-group substitution)."""
    out = {}
    for k in range(1, 7):
        substituted = substitute(v[k], THETA_PRIME)
        expected = [k]
        ok = (substituted == expected)
        out[k] = {"v_k": v[k], "theta_prime_of_v_k": substituted,
                  "expected": expected, "match": ok}
    return out


# ---------------------------------------------------------------------
# Step 2+3: 17 words, free reduction.
# ---------------------------------------------------------------------

def build_17_words(v: dict[int, list[int]]) -> tuple[dict[str, list[int]], dict[str, dict[str, int]]]:
    """Returns (words, length_budget_log). length_budget_log records, per
    word, the source relator/generator length (over F1..F6) and the
    resulting reduced word length (over a_ij) -- mathematician instruction
    (point 5): R_j(v(a)) can blow up under substitution, log it."""
    words: dict[str, list[int]] = {}
    budget: dict[str, dict[str, int]] = {}
    for i, r in enumerate(PFP_RELATORS, start=1):
        out = substitute(r, v)
        words[f"pfp_relator_{i}"] = out
        budget[f"pfp_relator_{i}"] = {"source_length_over_F": len(r), "reduced_length_over_a": len(out)}
    for i in range(1, 7):
        w_i = THETA_PRIME[i]  # theta'(a_i) as a word over F1..F6
        w_i_of_v = substitute(w_i, v)  # w_i(v(a)), a word over a_ij
        closure = reduce_word([-i] + w_i_of_v)  # a_i^-1 * w_i(v(a))
        words[f"closure_{i}"] = closure
        budget[f"closure_{i}"] = {"source_length_over_F": len(w_i), "reduced_length_over_a": len(closure)}
    return words, budget


# ---------------------------------------------------------------------
# Step 4: PC-1 normal form (Phat's own rewrite system), bounded greedy
# search using BOTH algebraic consequences of each g^-1 h g = W relation:
#   (R1)  h g  ->  g W        (from left-multiplying by g)
#   (R2)  g^-1 h  ->  W g^-1  (from right-multiplying by g^-1)
# applied at any adjacent pair (g in X1 u X2, h in the level(s) g acts on
# per the relation catalogue), plus their formal inverses (reading the
# substitution the other way, i.e. reversing R1/R2 whenever the matching
# side appears), and ordinary free reduction. This searches for ANY
# reduction path to the empty word rather than committing to a single
# canonical push-direction, since correctness (finding a path) matters
# more here than canonicity.
# ---------------------------------------------------------------------

# FWD catalogue: (g_idx, h_idx) -> W, meaning g^-1 h g = W (extracted
# directly from PHAT_RELATORS: each relator is [-g,h,g] ++ inv_word(W)).
FWD_CATALOGUE: dict[tuple[int, int], list[int]] = {}
for _r in PHAT_RELATORS:
    _g = -_r[0]
    _h = _r[1]
    assert _r[2] == _g
    _w_inv = _r[3:]
    _w = inv_word(_w_inv)
    FWD_CATALOGUE[(_g, _h)] = _w

# REV catalogue: (g_idx, h_idx) -> W', meaning g h g^-1 = W' (i.e.
# phi_g^-1(h) = W', the missing "other direction" -- without this, only 4
# of the 8 sign/order combinations of an adjacent (outer-letter, X-level-
# letter) pair are rewritable, and longer words (e.g. the pfp_relator_*
# words after v-substitution) get stuck with no applicable move. Computed
# via GAP's InverseGeneralMapping on the same phi_g homomorphisms already
# built and confirmed bijective in G12/V1 -- see
# search/koubou158_completeness_phiinv_v1.g, output transcribed verbatim
# below (index convention: 1=a12,2=a13,3=a14,4=a23,5=a24,6=a34).
REV_CATALOGUE: dict[tuple[int, int], list[int]] = {
    (1, 3): [-5, 3, 5],                          # a12: a14 -> a24^-1 a14 a24
    (1, 5): [-5, -3, 5, 3, 5],                    # a12: a24 -> a24^-1 a14^-1 a24 a14 a24
    (1, 6): [6],                                  # a12: a34 -> a34
    (2, 3): [-6, 3, 6],                           # a13: a14 -> a34^-1 a14 a34
    (2, 5): [-6, -3, 6, 3, 5, -3, -6, 3, 6],       # a13: a24 -> a34^-1 a14^-1 a34 a14 a24 a14^-1 a34^-1 a14 a34
    (2, 6): [-6, -3, 6, 3, 6],                    # a13: a34 -> a34^-1 a14^-1 a34 a14 a34
    (4, 3): [3],                                  # a23: a14 -> a14
    (4, 5): [-6, 5, 6],                           # a23: a24 -> a34^-1 a24 a34
    (4, 6): [-6, -5, 6, 5, 6],                    # a23: a34 -> a34^-1 a24^-1 a34 a24 a34
    (1, 2): [-4, 2, 4],                           # a12: a13 -> a23^-1 a13 a23
    (1, 4): [-4, -2, 4, 2, 4],                    # a12: a23 -> a23^-1 a13^-1 a23 a13 a23
}
for _key, _w in REV_CATALOGUE.items():
    assert reduce_word(_w) == _w, _key


def all_rewrite_candidates(word: list[int]) -> list[list[int]]:
    """All words reachable from `word` by ONE application of free
    reduction or ONE of the 8 conjugation-derived rewrite rules (I-VIII,
    see module docstring / commit history for the algebraic derivation --
    all 8 sign/order combinations of an adjacent (g, h) pair are covered
    now, using both FWD (g^-1 h g = W) and REV (g h g^-1 = W') data)."""
    candidates: list[list[int]] = []
    n = len(word)
    for i in range(n - 1):
        if word[i] == -word[i + 1]:
            candidates.append(word[:i] + word[i + 2:])
    for i in range(n - 1):
        x, y = word[i], word[i + 1]
        rest_before, rest_after = word[:i], word[i + 2:]

        # --- FWD-derived rules I-IV (g second) ---
        # (I)   [h+, g+] -> [g+] + W
        if x > 0 and y > 0 and (y, x) in FWD_CATALOGUE:
            w = FWD_CATALOGUE[(y, x)]
            candidates.append(reduce_word(rest_before + [y] + w + rest_after))
        # (II)  [g-, h+] -> W + [g-]
        if x < 0 and y > 0 and (-x, y) in FWD_CATALOGUE:
            w = FWD_CATALOGUE[(-x, y)]
            candidates.append(reduce_word(rest_before + w + [x] + rest_after))
        # (III) [h-, g+] -> [g+] + invW
        if x < 0 and y > 0 and (y, -x) in FWD_CATALOGUE:
            w = FWD_CATALOGUE[(y, -x)]
            candidates.append(reduce_word(rest_before + [y] + inv_word(w) + rest_after))
        # (IV)  [g-, h-] -> invW + [g-]
        if x < 0 and y < 0 and (-x, -y) in FWD_CATALOGUE:
            w = FWD_CATALOGUE[(-x, -y)]
            candidates.append(reduce_word(rest_before + inv_word(w) + [x] + rest_after))

        # --- REV-derived rules V-VIII (g first) ---
        # (V)   [g+, h+] -> W' + [g+]
        if x > 0 and y > 0 and (x, y) in REV_CATALOGUE:
            wp = REV_CATALOGUE[(x, y)]
            candidates.append(reduce_word(rest_before + wp + [x] + rest_after))
        # (VI)  [g+, h-] -> invW' + [g+]
        if x > 0 and y < 0 and (x, -y) in REV_CATALOGUE:
            wp = REV_CATALOGUE[(x, -y)]
            candidates.append(reduce_word(rest_before + inv_word(wp) + [x] + rest_after))
        # (VII) [h+, g-] -> [g-] + W'
        if x > 0 and y < 0 and (-y, x) in REV_CATALOGUE:
            wp = REV_CATALOGUE[(-y, x)]
            candidates.append(reduce_word(rest_before + [y] + wp + rest_after))
        # (VIII)[h-, g-] -> [g-] + invW'
        if x < 0 and y < 0 and (-y, -x) in REV_CATALOGUE:
            wp = REV_CATALOGUE[(-y, -x)]
            candidates.append(reduce_word(rest_before + [y] + inv_word(wp) + rest_after))

    seen = set()
    uniq = []
    for c in candidates:
        t = tuple(c)
        if t not in seen:
            seen.add(t)
            uniq.append(c)
    return uniq


def reduce_via_pc1(word: list[int], max_steps: int = 200000) -> dict[str, Any]:
    """Best-first search (proper priority queue on word length, ties
    broken by insertion order) over the 8-rule rewrite system. Returns
    the shortest word found and whether the empty word was reached."""
    import heapq
    word = reduce_word(word)
    counter = 0
    heap = [(len(word), counter, word)]
    visited = {tuple(word)}
    steps = 0
    best = word
    while heap and steps < max_steps:
        _, _, current = heapq.heappop(heap)
        if not current:
            return {"reduced_to_empty": True, "final_word": [], "steps": steps}
        if len(current) < len(best):
            best = current
        for cand in all_rewrite_candidates(current):
            t = tuple(cand)
            if t not in visited:
                visited.add(t)
                if not cand:
                    return {"reduced_to_empty": True, "final_word": [], "steps": steps}
                counter += 1
                heapq.heappush(heap, (len(cand), counter, cand))
        steps += 1
    return {"reduced_to_empty": False, "final_word": best, "steps": steps,
            "search_exhausted_or_capped": True}


def selftest_phat_relators() -> dict[str, Any]:
    """Bidirectional self-test (mathematician instruction, pitfall-D):
    (i) Phat's own 11 relators must reduce to empty (11/11);
    (ii) a12 alone (a genuinely non-trivial generator) must NOT reduce to
         empty -- otherwise the rewrite search is unsound (e.g. an
         over-eager candidate generator that collapses everything), and a
         one-sided pass (i) alone would not catch that."""
    results = []
    all_ok = True
    for i, r in enumerate(PHAT_RELATORS, start=1):
        res = reduce_via_pc1(r)
        ok = res["reduced_to_empty"]
        all_ok = all_ok and ok
        results.append({"relator_index": i, "reduced_to_empty": ok,
                        "steps": res["steps"], "final_word": res.get("final_word")})
    negative_control = reduce_via_pc1([1])  # bare a12, must NOT vanish
    negative_control_ok = not negative_control["reduced_to_empty"]
    return {
        "all_11_reduce_to_empty": all_ok,
        "per_relator": results,
        "negative_control_a12_survives": negative_control_ok,
        "negative_control_detail": negative_control,
        "bidirectional_selftest_pass": all_ok and negative_control_ok,
    }


def main() -> int:
    import time
    t_start = time.monotonic()

    v = derive_v()
    v_verify = verify_v(v)
    step1_ok = all(row["match"] for row in v_verify.values())
    # mathematician point 1: if step1 passes for all 6, w: F(a) -> F(F) is
    # a surjection between rank-6 free groups, hence (Hopfian property) an
    # isomorphism -- so the 6 closure words a_i^-1*w_i(v(a)) are ALREADY
    # forced to vanish in F(a) as a consequence, mathematically redundant
    # once step1 passes. They are computed and checked below anyway, as an
    # IMPLEMENTATION CANARY (a bug that broke this would be a strong signal
    # something upstream is wrong), not as load-bearing content: the real
    # mathematical content is the 11 pfp_relator words alone.
    hopf_argument_applies = step1_ok

    words17, length_budget = build_17_words(v)
    core_11 = {name: w for name, w in words17.items() if name.startswith("pfp_relator_")}
    canary_6 = {name: w for name, w in words17.items() if name.startswith("closure_")}

    step3_free: dict[str, Any] = {}
    residue: dict[str, list[int]] = {}
    for name, w in words17.items():
        vanished = (len(w) == 0)
        step3_free[name] = {"word": w, "vanishes_freely": vanished, "length": len(w),
                            "length_budget": length_budget[name]}
        if not vanished:
            residue[name] = w
    core_11_free = {name: r["vanishes_freely"] for name, r in step3_free.items() if name.startswith("pfp_relator_")}
    canary_6_free = {name: r["vanishes_freely"] for name, r in step3_free.items() if name.startswith("closure_")}
    core_11_all_free = all(core_11_free.values())
    canary_6_all_free = all(canary_6_free.values())
    step3_all_free = core_11_all_free and canary_6_all_free

    # Step 4 self-test FIRST (required by instructions, bidirectional per
    # point 5), regardless of whether residue is empty, since it validates
    # the rewrite machinery before it is trusted on any residue.
    selftest = selftest_phat_relators()

    step4_results: dict[str, Any] = {}
    if residue:
        for name, w in residue.items():
            step4_results[name] = reduce_via_pc1(w)
        step4_all_ok = all(r["reduced_to_empty"] for r in step4_results.values())
    else:
        step4_all_ok = None  # not needed

    # Core (the 11 pfp_relator words) is established iff every one of them
    # is EITHER already freely empty (step 3) OR, if it landed in the step
    # 3 residue, reduces to empty via the self-tested PC-1 rewriter.
    core_11_established = True
    for name in core_11:
        if step3_free[name]["vanishes_freely"]:
            continue
        res = step4_results.get(name)
        if res is None or not res["reduced_to_empty"]:
            core_11_established = False
            break

    canary_6_established = True
    for name in canary_6:
        if step3_free[name]["vanishes_freely"]:
            continue
        res = step4_results.get(name)
        if res is None or not res["reduced_to_empty"]:
            canary_6_established = False
            break

    selftest_pass = selftest["bidirectional_selftest_pass"]

    # D1 (quotient direction) is established iff: step1 (constructive
    # generation, load-bearing) passes, the 11 core words are all trivial
    # in Phat (load-bearing), the PC-1 rewrite self-test passes
    # bidirectionally whenever it was actually invoked, and the 6 closure
    # words (implementation canary) also came out trivial.
    step4_was_used = len(residue) > 0
    rewriter_trusted = (not step4_was_used) or selftest_pass
    d1_established = (step1_ok and core_11_established and canary_6_established
                      and rewriter_trusted)

    wall_seconds = time.monotonic() - t_start

    cert: dict[str, Any] = {
        "schema": "koubou158-completeness-d1/v3",
        "lane": "koubou158-completeness-v0",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "commander instruction 2026-08-22 (second and third "
                       "followups): direction correction (check Pfp's "
                       "relators inside Phat, which has PC-1 normal form) "
                       "+ mathematician-approved refinements to the "
                       "17-word pipeline (points 1-6 of the third "
                       "followup).",
        "provenance_note_pitfall_A": "theta'(a_ij) values (F1..F6 words) "
            "are TRANSCRIBED VERBATIM from "
            "search/koubou158_completeness_d1_v1.g's GAP session output "
            "(Image(iso,.) on the a_ij sigma-word formula, i.e. "
            "Reidemeister-Schreier coset-table rewriting -- NOT re-"
            "verified against B4's word problem here, per mathematician "
            "instruction: 'w_i の正しさを B4 側で逆検証しようとするな'. "
            "Soundness rests on the Reidemeister-Schreier theorem "
            "(coset-table rewriting is deterministic and correct for a "
            "finite-index subgroup by construction), not on B4 "
            "automaticity/faithfulness. A_i in kernel membership was "
            "confirmed via the trivial S4-permutation-image check "
            "(all_a_ij_words_in_kernel=true in that GAP session), which "
            "needs no word-problem solving. An independent SECOND SYSTEM "
            "re-running the same GAP call chain (search/"
            "koubou158_completeness_d1_v1.g, SHA-pinned) to reproduce "
            "theta' from scratch is NOT YET DONE -- flagged as an open "
            "item for the checker side (crosscheck/), per the project's "
            "searcher/checker separation discipline.",
        "step1_triangle_inversion": {
            "v_k": {str(k): v[k] for k in range(1, 7)},
            "verification": {str(k): row for k, row in v_verify.items()},
            "all_verified": step1_ok,
            "note": "theta'(v_k(a)) free-reduces to the bare generator F_k "
                    "for all k=1..6 (w composed with v = id_{F(F)}, checked "
                    "by free reduction, NOT by Pfp equality -- per point 4) "
                    "-- this is the constructive proof that a_ij generate "
                    "U (= im(theta') as a subgroup of Pfp / equivalently "
                    "that w: F(a) -> F(F) is onto), with NO word-problem "
                    "solving. LOAD-BEARING, not omittable.",
            "hopf_argument": "since step1 verifies w: F(a) -> F(F) (both "
                             "free of rank 6) is surjective on generators, "
                             "the Hopfian property of finitely generated "
                             "free groups makes w an ISOMORPHISM -- hence "
                             "the 6 closure words are already forced "
                             "trivial in F(a) as a consequence of step1 "
                             "alone. This DOES NOT replace checking them "
                             "(kept as an implementation canary below), "
                             "but explains why the real mathematical "
                             "content is carried by the 11 core words.",
            "hopf_argument_applies": hopf_argument_applies,
        },
        "step2_17_words": {
            "core_11_pfp_relators": {name: w for name, w in core_11.items()},
            "canary_6_closure_words": {name: w for name, w in canary_6.items()},
            "note": "no syntax-match shortcut used anywhere (mathematician "
                    "point 3, explicitly abolished): every one of the 17 "
                    "words below is v-substituted and reduced from "
                    "scratch, never compared to Phat's relators by shape/"
                    "cyclic-permutation/conjugacy pattern-matching.",
        },
        "step3_free_reduction": {
            "results": step3_free,
            "length_budget_note": "source_length_over_F = length of the "
                "Pfp relator / theta'(a_i) word being substituted; "
                "reduced_length_over_a = length after v-substitution and "
                "full free reduction (mathematician point 5: substitution "
                "can blow up word length -- logged per word above in "
                "step3_free_reduction.results[*].length_budget).",
            "core_11_all_vanish_freely": core_11_all_free,
            "canary_6_all_vanish_freely": canary_6_all_free,
            "all_17_vanish_freely": step3_all_free,
        },
        "step4_pc1_selftest": {
            "note": "BIDIRECTIONAL self-test per mathematician point 5/D: "
                    "(i) Phat's own 11 relators reduce to empty (11/11), "
                    "AND (ii) a bare non-trivial generator (a12) does NOT "
                    "reduce to empty -- guards against a one-sided pass "
                    "that a trivially-collapsing (unsound) rewriter would "
                    "also produce. Run BEFORE trusting the rewriter on any "
                    "step3 residue.",
            "result": selftest,
            "rewriter_was_invoked_on_residue": step4_was_used,
            "rewriter_trusted": rewriter_trusted,
        },
        "step4_residue_reduction": step4_results if residue else "not needed (step 3 already vanished all 17 freely)",
        "step5_grading": {
            "core_11_established": core_11_established,
            "canary_6_established": canary_6_established,
            "d1_established_this_run": d1_established,
            "grading_decision": "mathematician APPROVED lifting the hold "
                "(third followup, point 6): if the 11 core words pass, "
                "quotient_direction_certified is now AUTHORIZED to flip "
                "to true. Claim scope, exactly as instructed: 'Phat is a "
                "quotient of P4' (via theta: Phat -> P4, established here "
                "one-directionally), NOT 'Phat = P4' (that would be (D2), "
                "unestablished, not claimed). Non-membership at Phat "
                "propagates upward via H_1(H;F3) -> H_1(Hhat;F3) surjecting "
                "(the direction that matters for L1/D18's soundness), "
                "closing the false-positive path the falsifier originally "
                "flagged (section 7.1).",
        },
        "theorem_boundary_update": {
            "presentation_completeness_assumed": not d1_established,
            "quotient_direction_certified": d1_established,
            "note": "true iff d1_established_this_run is true (see "
                    "step5_grading). Does NOT set/imply "
                    "presentation_completeness in the (D2) sense (Phat = "
                    "P4, kernel of theta trivial) -- that remains "
                    "unestablished and unclaimed.",
        },
        "wall_seconds": wall_seconds,
        "grade": "candidate; machine-verified per the mathematician-"
                "approved 17-word pipeline (Pfp relators checked inside "
                "Phat via the theta'-triangle inversion); "
                "quotient_direction_certified authorized by mathematician "
                "(third followup) -- flips to true iff this run's core-11 "
                "check passes (see theorem_boundary_update). Independent "
                "second-system reproduction of theta' (GAP re-run) not "
                "yet done -- see provenance_note_pitfall_A.",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_completeness_d1_v3_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    assert readback == text, "checked-write readback mismatch"

    print(f"D1_PYTHON_V1 output={out_path.as_posix()}")
    print(f"  step1_all_verified={step1_ok}")
    print(f"  core_11_all_vanish_freely={core_11_all_free} canary_6_all_vanish_freely={canary_6_all_free}")
    print(f"  step4_selftest_bidirectional_pass={selftest_pass} "
          f"(11/11 relators empty={selftest['all_11_reduce_to_empty']}, "
          f"a12 survives={selftest['negative_control_a12_survives']})")
    if residue:
        print(f"  residue_count={len(residue)} step4_results={ {k: v['reduced_to_empty'] for k,v in step4_results.items()} }")
    print(f"  d1_established_this_run={d1_established} wall_seconds={wall_seconds:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
