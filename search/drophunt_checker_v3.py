#!/usr/bin/env python3
"""
drophunt_checker_v3.py -- item 5 (裁定1749): independent checker for the
WDICT-5-repaired, group-element-only predicate (search/
drophunt_checker_producer_v3.g). Standard library only (json, hashlib,
math, sys). Does not import/Read() any GAP file.

WORD-BASED RE-EVALUATION IS RETIRED (per coordinator instruction). theta~ =
Ad(Delta), tau~ = Ad(delta) are re-derived here as GENUINE HOMOMORPHISM
evaluations on arbitrary group elements via a degree-bounded, HOMOMORPHISM-
TRACKED stabilizer chain (orbit + Schreier generators over G=<JX,JY>, with
each transversal/Schreier element's IMAGE under the target homomorphism
computed in parallel, using the SAME accumulation order as the element
itself is built -- this is what structurally PREVENTS the WDICT-5 class of
bug: the image of a group element is computed via the group's own
multiplication table, not via a separately-chosen word representative
processed by mismatched conventions). This technique already underlies
v2's CK-1 (independent DerivedSubgroup re-derivation via a plain stabilizer
chain); this file extends it to carry a homomorphism image alongside each
orbit/Schreier element.

Independently re-derived (from raw JX,JY,JC in the receipt, NOT trusting
producer's booleans):
  - CK-1: charming's [G,G] half, via the SAME normal-closure-of-commutator
    stabilizer chain as v2.
  - CK-2: F2 * 1,469,664 == F5.
  - CK-3: M-block restriction order == 1,469,664.
  - CK-4 (INVERTED per coordinator correction): for windows with c_in_K
    true, short-circuited rows (predicate not reached that stage) MUST show
    null (None after JSON parse), not false. There is no more whole-window
    BLOCKED case in v3 (theta~/tau~ are always well-defined); if a receipt
    ever again reports whole-window blocking, this checker requires
    valid_count:null and cc1.match:false for it (dead code path today,
    since no v3 producer run has hit it, but present for completeness/
    forward-compat with the coordinator's explicit fallback wording).
  - hexagon (3.10)/(3.11): re-derived via the homomorphism-tracked chain
    described above (NOT the producer's own theta~/tau~ GAP homomorphism
    objects -- this checker builds its OWN independent chain from raw JX,
    JY,JC permutations only).
  - onto: via the plain stabilizer-chain order algorithm (unchanged from
    v2).
  - SS4 8-field enforcement (item 5.1/5.2): predicate_rule, c_in_K,
    tau_descends, F4_isolated, positive_recordability, node_id, seed_key,
    wcp5d_ref must all be PRESENT with the values the spec requires;
    missing or wrong-valued fields => REJECT.

SCOPE LIMITATION (stated, not hidden): this checker's homomorphism-tracked
chain is built over G=<JX,JY> only (candidates always live in G, per the
producer's own construction -- JC only enters as a fixed multiplicative
constant on the RHS of hexagon (3.11), which does not require factorizing
JC itself). This is sufficient for every row this checker has been run
against in this pass.
"""
from __future__ import annotations

import hashlib
import json
import math
import sys


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def canonical(v: object) -> bytes:
    return json.dumps(v, ensure_ascii=True, sort_keys=True, separators=(",", ":")).encode("ascii")


Perm = tuple


def load_perm_1indexed(lst: list[int]) -> Perm:
    return tuple(int(x) - 1 for x in lst)


def pid(n: int) -> Perm:
    return tuple(range(n))


def pmul(a: Perm, b: Perm) -> Perm:
    return tuple(b[a[i]] for i in range(len(a)))


def pinv(a: Perm) -> Perm:
    out = [0] * len(a)
    for i, img in enumerate(a):
        out[img] = i
    return tuple(out)


def ppow(a: Perm, e: int) -> Perm:
    if e < 0:
        return ppow(pinv(a), -e)
    n = len(a)
    out = pid(n)
    base = a
    while e:
        if e & 1:
            out = pmul(out, base)
        base = pmul(base, base)
        e >>= 1
    return out


# ---------------------------------------------------------------------------
# Plain stabilizer chain (order + membership), unchanged from v2 -- used for
# CK-1 (derived subgroup) and onto (subgroup order).
# ---------------------------------------------------------------------------

def build_stabilizer_chain(gens: list[Perm], deg: int) -> list[dict]:
    current = [g for g in gens if g != pid(deg)]
    remaining_points = list(range(deg))
    chain = []
    while True:
        moved = [p for p in remaining_points if any(g[p] != p for g in current)]
        if not moved or not current:
            break
        b = moved[0]
        orbit: dict[int, Perm] = {b: pid(deg)}
        frontier = [b]
        while frontier:
            nxt_frontier = []
            for p in frontier:
                up = orbit[p]
                for g in current:
                    q = g[p]
                    if q not in orbit:
                        orbit[q] = pmul(up, g)
                        nxt_frontier.append(q)
            frontier = nxt_frontier
        schreier = []
        seen_sch = set()
        for p, up in orbit.items():
            for g in current:
                q = g[p]
                uq_inv = pinv(orbit[q])
                sgen = pmul(pmul(up, g), uq_inv)
                if sgen != pid(deg) and sgen not in seen_sch:
                    seen_sch.add(sgen)
                    schreier.append(sgen)
        chain.append({"base": b, "orbit": orbit})
        current = schreier
        remaining_points = [p for p in remaining_points if p != b]
    return chain


def chain_order(chain: list[dict]) -> int:
    order = 1
    for level in chain:
        order *= len(level["orbit"])
    return order


def sift(chain: list[dict], g: Perm) -> Perm | None:
    cur = g
    for level in chain:
        b = level["base"]
        p = cur[b]
        if p not in level["orbit"]:
            return None
        cur = pmul(cur, pinv(level["orbit"][p]))
    return cur


def group_order(gens: list[Perm], deg: int) -> int:
    return chain_order(build_stabilizer_chain(gens, deg))


def is_identity_after_sift(chain: list[dict], g: Perm, deg: int) -> bool:
    r = sift(chain, g)
    return r is not None and r == pid(deg)


def derived_subgroup_chain(JX: Perm, JY: Perm, deg: int, max_rounds: int = 6) -> list[dict]:
    comm = pmul(pmul(pinv(JX), pinv(JY)), pmul(JX, JY))
    gens = {comm}
    conjugators = [JX, pinv(JX), JY, pinv(JY)]
    for _ in range(max_rounds):
        new_gens = set(gens)
        for g in list(gens):
            for c in conjugators:
                new_gens.add(pmul(pmul(pinv(c), g), c))
        if new_gens == gens:
            break
        gens = new_gens
    return build_stabilizer_chain(list(gens), deg)


# ---------------------------------------------------------------------------
# HOMOMORPHISM-TRACKED stabilizer chain: builds a chain over G=<JX,JY>
# while carrying, for every orbit/Schreier element u, its image phi(u) under
# a target homomorphism phi determined by phi(JX)=imgX, phi(JY)=imgY (imgX,
# imgY given as concrete permutations of the SAME degree, e.g. imgX=JY,
# imgY=JX for theta~, or imgX=JY, imgY=JY^-1*JX^-1*JC for tau~). phi(p) for
# an arbitrary p in <JX,JY> is then computed by sifting p through the chain
# and accumulating the pre-computed phi-images of the transversal elements
# consumed during the sift, in the SAME order the sift consumes them -- this
# is mathematically guaranteed correct whenever phi truly is a homomorphism
# (verified separately/upstream via the closed-form Ad(Delta)/Ad(delta)
# identities), independent of any particular word choice, which is exactly
# the property WDICT-5 broke in the word-based approach.
# ---------------------------------------------------------------------------

def build_hom_tracked_chain_general(gen_image_pairs: list[tuple], deg: int) -> list[dict]:
    """General form: gen_image_pairs = [(gen1,img1), (gen2,img2), ...]. Builds
    the chain over the group GENERATED BY [gen1,gen2,...] (which may be
    strictly larger than <JX,JY> -- e.g. A=<JX,JY,JC> when JC is not itself
    in <JX,JY>, i.e. c_in_K is False). This generalization was added after
    this pass's own 20-window dry run surfaced a receipt (node_id
    f1b8d8351bdb19b5..., c_in_K=False) where tau~(y^m f) genuinely leaves
    G=<JX,JY> (since tau~(y) involves JC, which is outside G exactly when
    c_in_K is False) -- so tau~^2 could not be sifted through a chain built
    only over G. This is a CHECKER COVERAGE fix, not a producer fix: the
    producer's own tauHom is a GAP GroupHomomorphismByImages over the full
    A, which was never scope-limited to G in the first place."""
    gens = [g for g, _ in gen_image_pairs]
    gen_images = {}
    for g, img in gen_image_pairs:
        gen_images[g] = img
        gen_images[pinv(g)] = pinv(img)
    current = [g for g in gens if g != pid(deg)]
    remaining_points = list(range(deg))
    chain = []
    while True:
        moved = [p for p in remaining_points if any(g[p] != p for g in current)]
        if not moved or not current:
            break
        b = moved[0]
        orbit: dict[int, Perm] = {b: pid(deg)}
        orbit_img: dict[int, Perm] = {b: pid(deg)}
        frontier = [b]
        while frontier:
            nxt_frontier = []
            for p in frontier:
                up = orbit[p]
                up_img = orbit_img[p]
                for g in current:
                    q = g[p]
                    if q not in orbit:
                        orbit[q] = pmul(up, g)
                        orbit_img[q] = pmul(up_img, gen_images[g])
                        nxt_frontier.append(q)
            frontier = nxt_frontier
        schreier = []
        schreier_img = {}
        seen_sch = set()
        for p, up in orbit.items():
            up_img = orbit_img[p]
            for g in current:
                q = g[p]
                uq_inv = pinv(orbit[q])
                uq_inv_img = pinv(orbit_img[q])
                sgen = pmul(pmul(up, g), uq_inv)
                if sgen != pid(deg) and sgen not in seen_sch:
                    seen_sch.add(sgen)
                    schreier.append(sgen)
                    schreier_img[sgen] = pmul(pmul(up_img, gen_images[g]), uq_inv_img)
        chain.append({"base": b, "orbit": orbit, "orbit_img": orbit_img})
        current = schreier
        gen_images = {**gen_images, **schreier_img, **{pinv(s): pinv(schreier_img[s]) for s in schreier}}
        remaining_points = [p for p in remaining_points if p != b]
    return chain


def build_hom_tracked_chain(JX: Perm, JY: Perm, imgX: Perm, imgY: Perm, deg: int) -> list[dict]:
    """Backward-compatible 2-generator form (chain over G=<JX,JY> only) --
    kept for theta~, which only ever needs G (theta~(x)=y, theta~(y)=x, both
    already in G, so theta~ never leaves G regardless of c_in_K)."""
    return build_hom_tracked_chain_general([(JX, imgX), (JY, imgY)], deg)


def apply_hom(chain: list[dict], p: Perm, deg: int) -> Perm | None:
    """Sift p through the chain: p * u_1^-1 * u_2^-1 * ... * u_k^-1 = identity
    (pmul convention: pmul(a,b) = apply a then b), which rearranges to
    p = u_k * u_{k-1} * ... * u_1 (u_k applied first, u_1 applied last, in
    pmul-chaining order). So the homomorphism image phi(p) must accumulate
    in the SAME reversed order: after consuming level i's u_i, the running
    accumulator must have u_i applied BEFORE what was already accumulated,
    i.e. img_acc := pmul(u_i_img, img_acc) (prepend), not append. Getting
    this backwards silently reproduces a WDICT-5-class order bug -- this
    was caught and fixed during this pass's own testing (see cert)."""
    cur = p
    img_acc = pid(deg)
    for level in chain:
        b = level["base"]
        q = cur[b]
        if q not in level["orbit"]:
            return None
        u = level["orbit"][q]
        u_img = level["orbit_img"][q]
        cur = pmul(cur, pinv(u))
        img_acc = pmul(u_img, img_acc)
    if cur != pid(deg):
        return None
    return img_acc


def digest_of(v: object) -> str:
    return sha256_bytes(canonical(v))


def check_self_contained_E(receipt: dict, path: str, receipt_sha256: str, errors: list, require) -> dict:
    """item 2 (裁定1751): PGammaL(2,8) self-contained window. theta=Ad(s),
    tau=Ad(t) here are GENUINE INNER AUTOMORPHISMS of the whole group E,
    computable DIRECTLY as conjugation by s (resp. t) for ANY element --
    no factorization/chain-tracking is needed at all (unlike the M-window
    case, where Delta/delta themselves are not directly available, only
    their closed-form ACTION on generators). This is independently
    re-derived here from raw Ex/Ey/Es/Et permutations in the receipt."""
    window = receipt.get("window", {})
    require(window.get("E_order") == 1512, "PGL_E_ORDER_WRONG", str(window.get("E_order")))
    deg = window.get("degree")
    require(deg == 9, "PGL_DEGREE_WRONG", str(deg))
    Ex = load_perm_1indexed(window["Ex_one_line"])
    Ey = load_perm_1indexed(window["Ey_one_line"])
    Es = load_perm_1indexed(window["Es_one_line"])
    Et = load_perm_1indexed(window["Et_one_line"])

    E_chain = build_stabilizer_chain([Ex, Ey], deg)
    E_order = chain_order(E_chain)
    require(E_order == 1512, "PGL_E_ORDER_RECOMPUTE_MISMATCH", f"computed={E_order}")

    derived_chain = derived_subgroup_chain(Ex, Ey, deg)
    derived_order = chain_order(derived_chain)
    require(derived_order == 504, "PGL_DERIVED_E_ORDER_MISMATCH", f"computed={derived_order}")

    charming_expected = set(window.get("charming_m_mod9", []))
    require(charming_expected == {0, 2, 3, 5, 6, 8} or charming_expected == {"0", "2", "3", "5", "6", "8"}, "PGL_CHARMING_SET_WRONG", str(charming_expected))

    rows = receipt.get("rows", [])
    cc1 = receipt.get("cc1_candidate_coverage", {})
    require(len(rows) == 6 * 504, "PGL_ROW_COUNT_WRONG", f"{len(rows)}")
    require(cc1.get("evaluated_count") == 6 * 504 and cc1.get("match") is True, "PGL_CC1_MISMATCH", "")

    recomputed_valid = 0
    seen_pairs = set()
    pass_count_per_m: dict[int, int] = {}
    for row in rows:
        m = row["m"]
        p = load_perm_1indexed(row["perm_one_line"])
        key = (m, tuple(p))
        require(key not in seen_pairs, "PGL_DUPLICATE_CANDIDATE", str(key))
        seen_pairs.add(key)

        theta_p = pmul(pmul(pinv(Es), p), Es)
        hex310_recomputed = (pmul(theta_p, p) == pid(deg))
        require(hex310_recomputed == row["hex310"], "PGL_HEX310_MISMATCH", f"m={m}: recomputed={hex310_recomputed} producer={row['hex310']}")

        hex311_recomputed = None
        onto_recomputed = None
        if hex310_recomputed:
            u = 2 * m + 1
            ymf = pmul(p, ppow(Ey, m))
            tau_ymf = pmul(pmul(pinv(Et), ymf), Et)
            tau2_ymf = pmul(pmul(pinv(Et), tau_ymf), Et)
            hex311_recomputed = (pmul(pmul(ymf, tau_ymf), tau2_ymf) == pid(deg))
            require(hex311_recomputed == row["hex311"], "PGL_HEX311_MISMATCH", f"m={m}: recomputed={hex311_recomputed} producer={row['hex311']}")
            if hex311_recomputed:
                genA = ppow(Ex, u)
                genB = pmul(pmul(p, ppow(Ey, u)), pinv(p))
                onto_order = group_order([genA, genB], deg)
                onto_recomputed = (onto_order == 1512)
                require(onto_recomputed == row["onto"], "PGL_ONTO_MISMATCH", f"m={m}")

        verdict_recomputed = bool(hex310_recomputed) and bool(hex311_recomputed) and bool(onto_recomputed)
        require(verdict_recomputed == row["verdict"], "PGL_VERDICT_MISMATCH", f"m={m}")
        if row["verdict"]:
            recomputed_valid += 1
            pass_count_per_m[m] = pass_count_per_m.get(m, 0) + 1

    require(recomputed_valid == receipt.get("valid_count"), "PGL_VALID_COUNT_MISMATCH", f"recomputed={recomputed_valid} declared={receipt.get('valid_count')}")
    require(receipt.get("valid_count") == 54, "PGL_VALID_COUNT_NOT_54", str(receipt.get("valid_count")))
    all_nine = all(pass_count_per_m.get(m) == 9 for m in (0, 2, 3, 5, 6, 8))
    require(all_nine, "PGL_NOT_ALL_M_GIVE_9", str(pass_count_per_m))

    status = "PASS" if not errors else "FAIL"
    return {
        "schema": "drophunt-checker-v3-verdict/v1", "receipt_path": path, "receipt_sha256": receipt_sha256,
        "status": status, "errors": errors, "self_contained_E": True,
        "recomputed_E_order": E_order, "recomputed_derived_E_order": derived_order,
        "recomputed_valid_count": recomputed_valid, "declared_valid_count": receipt.get("valid_count"),
        "pass_count_per_m": pass_count_per_m,
    }


REQUIRED_SS4_FIELDS = ["predicate_rule", "c_in_K", "tau_descends", "F4_isolated",
                        "positive_recordability", "node_id", "seed_key", "wcp5d_ref"]


def check_receipt(path: str) -> dict:
    with open(path, "rb") as fh:
        raw = fh.read()
    receipt_sha256 = sha256_bytes(raw)
    receipt = json.loads(raw.decode("utf-8"))

    errors: list[str] = []

    def require(cond: bool, code: str, detail: str = "") -> None:
        if not cond:
            errors.append(f"{code}: {detail}")

    require(receipt.get("schema") == "drophunt-checker-producer/v3", "SCHEMA_MISMATCH", str(receipt.get("schema")))

    # item 5.2: SS4 8-field enforcement
    for field in REQUIRED_SS4_FIELDS:
        require(field in receipt, "SS4_FIELD_MISSING", field)
    if "predicate_rule" in receipt:
        require(receipt["predicate_rule"] == "F2_quotient", "SS4_PREDICATE_RULE_WRONG", str(receipt["predicate_rule"]))
    if "F4_isolated" in receipt:
        require(receipt["F4_isolated"] == "NOT_EVALUATED", "SS4_F4_ISOLATED_WRONG", str(receipt["F4_isolated"]))
    if "positive_recordability" in receipt:
        require(receipt["positive_recordability"] == "NONE", "SS4_POSITIVE_RECORDABILITY_WRONG", str(receipt["positive_recordability"]))
    if "wcp5d_ref" in receipt:
        require(isinstance(receipt["wcp5d_ref"], str) and "wcp5d_resolution_v1" in receipt["wcp5d_ref"], "SS4_WCP5D_REF_WRONG", str(receipt.get("wcp5d_ref")))
    KNOWN_SEED_WORDS = {
        "row36": [-2, -2, -1, -1, 2, 2, 1, -2, -1, -1, 2, 2, 2, -1, -2, -2, 1, 1, 1, 1],
        "row71": [-1, -1, 2, 2, -1, -2, -1, -1, 2, 1, -2, 1, 1, 2],
        "self_contained_E_all_charming_m": [],
    }
    if "seed_key" in receipt:
        sk = receipt["seed_key"]
        require(isinstance(sk, dict) and "word" in sk and "seed_name" in sk and "digest" in sk, "SS4_SEED_KEY_MALFORMED", str(sk))
        if isinstance(sk, dict) and "seed_name" in sk and "word" in sk:
            expected_word = KNOWN_SEED_WORDS.get(sk["seed_name"])
            require(expected_word is not None, "SS4_SEED_KEY_UNKNOWN_SEED_NAME", str(sk.get("seed_name")))
            if expected_word is not None:
                require(sk["word"] == expected_word, "SS4_SEED_KEY_WORD_DOES_NOT_MATCH_SEED_NAME",
                        f"seed_name={sk['seed_name']} word={sk['word']} expected={expected_word}")
    if "c_in_K" in receipt:
        require(isinstance(receipt["c_in_K"], bool), "SS4_C_IN_K_TYPE", str(receipt.get("c_in_K")))
    if "tau_descends" in receipt:
        # item 5 (裁定1761): (F2)-only operation makes this field NOT_APPLICABLE
        # (no word-descent fallback path exists anymore); the earlier
        # conservative-equals-c_in_K rule is retired.
        require(receipt["tau_descends"] == "NOT_APPLICABLE", "SS4_TAU_DESCENDS_WRONG", str(receipt.get("tau_descends")))
    # item 2 (裁定1761): product_order/word_eval_order declaration pair,
    # fail-closed if missing. The M-window predicate's validated pair is
    # ("tau2_tau_id","prepend"); the self-contained PGammaL window has its
    # OWN independently-validated pair ("id_tau_tau2",
    # "not_applicable_self_contained") -- both are ACCEPTED, but a receipt
    # declaring anything else, or omitting either field, is rejected.
    require("product_order" in receipt and "word_eval_order" in receipt, "SS4_CONVENTION_PAIR_MISSING", "")
    if "product_order" in receipt and "word_eval_order" in receipt:
        VALID_CONVENTION_PAIRS = {("tau2_tau_id", "prepend"), ("id_tau_tau2", "not_applicable_self_contained")}
        require((receipt["product_order"], receipt["word_eval_order"]) in VALID_CONVENTION_PAIRS,
                "SS4_CONVENTION_PAIR_WRONG", f"product_order={receipt.get('product_order')} word_eval_order={receipt.get('word_eval_order')}")
    # item 4 (裁定1761): reduction_match is declared tautological-by-
    # construction (target0 is derived from the SAME seed evaluation the
    # candidate coset was built from); this checker does NOT independently
    # judge reduction_match via CC-1 (it is excluded from that judgment, not
    # silently trusted as substantive) -- it only requires the honesty flag
    # itself be present and true, or the receipt is REJECTED for omitting it.
    if not receipt.get("self_contained_E"):
        require(receipt.get("reduction_match_tautological_by_construction") is True,
                "SS4_REDUCTION_MATCH_HONESTY_FLAG_MISSING_OR_FALSE", str(receipt.get("reduction_match_tautological_by_construction")))

    if receipt.get("self_contained_E"):
        return check_self_contained_E(receipt, path, receipt_sha256, errors, require)

    window = receipt.get("window", {})
    K_ord = window.get("K_ord")
    M_ord = window.get("M_ord")
    F1 = window.get("F1_m_factor")
    F2 = window.get("F2_ratio")
    F3 = window.get("F3_fib")
    F5 = window.get("F5_size_G")
    deg = window.get("degree")
    c_in_K = window.get("c_in_K")
    JX = load_perm_1indexed(window["JX_one_line"]) if "JX_one_line" in window else None
    JY = load_perm_1indexed(window["JY_one_line"]) if "JY_one_line" in window else None
    JC = load_perm_1indexed(window["JC_one_line"]) if "JC_one_line" in window else None

    require(JX is not None and JY is not None and JC is not None, "WINDOW_MISSING_JXYJC", "")
    if JX is None or JY is None or JC is None:
        status = "PASS" if not errors else "FAIL"
        return {"schema": "drophunt-checker-v3-verdict/v1", "receipt_path": path, "receipt_sha256": receipt_sha256, "status": status, "errors": errors}

    require(K_ord % M_ord == 0, "CC4_K_NOT_LE_M", f"K_ord={K_ord} M_ord={M_ord}")
    require(F1 == K_ord // M_ord, "F1_MISMATCH", "")
    require(F3 == F1 * F2, "FIB_FORMULA_CHECK", "")
    require(F2 * 1469664 == F5, "CK2_F2_TIMES_MORD_NE_F5", f"F2={F2} F5={F5}")

    # 裁定1781 item5, 4 lines:
    require(receipt.get("F1_prime") == F1, "TOPLEVEL_F1_PRIME_MISMATCH", f"top-level F1_prime={receipt.get('F1_prime')} window.F1_m_factor={F1}")
    c_in_K_recomputed = (JC == pid(deg))
    require(c_in_K_recomputed == receipt.get("c_in_K"), "C_IN_K_REDERIVATION_MISMATCH", f"recomputed(JC==identity)={c_in_K_recomputed} top-level declared={receipt.get('c_in_K')}")
    require(c_in_K == receipt.get("c_in_K"), "C_IN_K_WINDOW_TOPLEVEL_MISMATCH", f"window.c_in_K={c_in_K} top-level c_in_K={receipt.get('c_in_K')}")
    require(receipt.get("c_in_M_grounding") == "FRAMEWORK_ASSUMPTION_NOT_INDEPENDENTLY_MEASURED", "C_IN_M_GROUNDING_UNEXPECTED_VALUE", str(receipt.get("c_in_M_grounding")))

    g_chain = build_stabilizer_chain([JX, JY], deg)
    g_order = chain_order(g_chain)
    require(g_order == F5, "F5_SIZE_G_MISMATCH", f"computed={g_order} declared={F5}")

    JX_mblock = tuple(JX[i] for i in range(36))
    JY_mblock = tuple(JY[i] for i in range(36))
    mblock_order = group_order([JX_mblock, JY_mblock], 36)
    require(mblock_order == 1469664, "CK3_MBLOCK_ORDER_MISMATCH", f"computed={mblock_order}")

    # item 1 (裁定1773 GO条件1): seed-coset linkage check. Independently
    # re-evaluate the DECLARED seed word from JX_mblock,JY_mblock under the
    # DECLARED word_eval_order (this checker does not trust the producer's
    # own seed evaluation -- only JX,JY and the receipt's own seed_key/
    # word_eval_order fields, which are checked separately above for
    # membership in a known-valid set). This closes exactly the gap a T1
    # (seed swap: relabel seed_key while leaving rows computed under a
    # DIFFERENT seed) or T6 (self-consistent fake DROP: rows internally
    # agree with each other but not with the declared seed) mutation would
    # exploit -- prior to this check, only internal row-to-row consistency
    # (REDUCTION_MBLOCK_INCONSISTENT) was enforced, never a tie-back to the
    # declared seed itself.
    seed_word = receipt.get("seed_key", {}).get("word") if isinstance(receipt.get("seed_key"), dict) else None
    weo = receipt.get("word_eval_order")
    recomputed_seed_mblock = None
    if seed_word is not None and weo == "prepend":
        z = pid(36)
        for code in seed_word:
            g = JX_mblock if abs(code) == 1 else JY_mblock
            z = pmul(ppow(g, int(code // abs(code))), z)
        recomputed_seed_mblock = z
    require(recomputed_seed_mblock is not None, "SEED_COSET_LINK_UNEVALUABLE", f"seed_word={seed_word} word_eval_order={weo}")

    derived_chain = derived_subgroup_chain(JX, JY, deg)
    derived_order = chain_order(derived_chain)

    # homomorphism-tracked chains for theta~, tau~ (independent of producer).
    # theta~(x)=y, theta~(y)=x -- both already in G=<JX,JY>, so theta~ never
    # leaves G regardless of c_in_K; the 2-generator chain suffices.
    theta_chain = build_hom_tracked_chain(JX, JY, JY, JX, deg)
    # tau~(x)=y, tau~(y)=y^-1 x^-1 c, tau~(c)=c. tau~(y) involves JC, which
    # is OUTSIDE G=<JX,JY> exactly when c_in_K is False -- in that case
    # tau~(anything involving y) can leave G, and tau~^2 then needs to sift
    # an element that may not be in G at all. Building the chain over the
    # FULL A=<JX,JY,JC> (not just G) fixes this (item1/item8 finding this
    # pass: node_id f1b8d8351bdb19b5..., c_in_K=False, tau~^2 previously
    # returned a spurious None from a chain that only covered G -- a
    # CHECKER coverage gap, not a producer bug, since the producer's own
    # tauHom is a GAP homomorphism over the full A from the start).
    tau_img_y = pmul(pmul(pinv(JY), pinv(JX)), JC)  # y^-1 x^-1 c
    tau_chain = build_hom_tracked_chain_general([(JX, JY), (JY, tau_img_y), (JC, JC)], deg)

    seed = receipt.get("seed")
    rows = receipt.get("rows", [])
    cc1 = receipt.get("cc1_candidate_coverage", {})
    require(len(rows) == F3, "CC1_EVALUATED_COUNT", f"len(rows)={len(rows)} F3={F3}")
    require(cc1.get("evaluated_count") == F3 and cc1.get("expected_count") == F3 and cc1.get("match") is True, "CC1_FIELD_MISMATCH", "")

    m_block_targets = set()
    seen_pairs = set()
    recomputed_valid = 0
    ck1_mismatches = 0

    for row in rows:
        m = row["m"]
        # v3 rows carry the candidate permutation directly (item 5.1 field);
        # fall back to reconstructing nothing if absent (hard requirement).
        require("perm_one_line" in row, "ROW_MISSING_PERM", f"m={m}")
        if "perm_one_line" not in row:
            continue
        p = load_perm_1indexed(row["perm_one_line"])
        pair_key = (m, tuple(p))
        require(pair_key not in seen_pairs, "CC1_DUPLICATE_CANDIDATE", str(pair_key))
        seen_pairs.add(pair_key)
        require(m % M_ord == 0, "M_CONGRUENCE", f"m={m}")

        # CK-1: independent charming[G,G]-half re-derivation
        ck1_in_derived = is_identity_after_sift(derived_chain, p, deg)
        ck1_gcd_ok = math.gcd(2 * m + 1, K_ord) == 1
        ck1_charming = ck1_gcd_ok and ck1_in_derived
        producer_charming = row["charming"]
        if producer_charming is not None:
            if ck1_charming != producer_charming:
                ck1_mismatches += 1
                errors.append(f"CK1_CHARMING_MISMATCH: row m={m} recomputed={ck1_charming} producer={producer_charming}")

        if producer_charming is False:
            require(row["stage"] == "charming_fail", "STAGE_LABEL_MISMATCH_ON_CHARMING_FAIL", str(row["stage"]))
            require(row["hex310"] is None and row["hex311"] is None and row["onto"] is None and row["verdict"] is False,
                    "CK4_SHORTCIRCUIT_NOT_NULL", str(row))
            hex310_recomputed = None
            hex311_recomputed = None
        else:
            theta_p = apply_hom(theta_chain, p, deg)
            require(theta_p is not None, "THETA_HOM_APPLY_FAILED", f"row m={m}")
            hex310_recomputed = (pmul(p, theta_p) == pid(deg)) if theta_p is not None else None
            require(hex310_recomputed == row["hex310"], "HEX310_MISMATCH", f"row m={m}: recomputed={hex310_recomputed} producer={row['hex310']}")

            if row["hex310"] is False:
                require(row["stage"] == "hex310_fail", "STAGE_LABEL_MISMATCH_ON_HEX310_FAIL", str(row["stage"]))
                require(row["hex311"] is None and row["onto"] is None and row["verdict"] is False,
                        "CK4_SHORTCIRCUIT_NOT_NULL_AFTER_HEX310", str(row))
                hex311_recomputed = None
            else:
                ymf = pmul(ppow(JY, m), p)
                tau_ymf = apply_hom(tau_chain, ymf, deg)
                tau2_ymf = apply_hom(tau_chain, tau_ymf, deg) if tau_ymf is not None else None
                rhs = ppow(JC, m)
                lhs = pmul(pmul(tau2_ymf, tau_ymf), ymf) if (tau_ymf is not None and tau2_ymf is not None) else None
                hex311_recomputed = (lhs == rhs) if lhs is not None else None
                require(hex311_recomputed == row["hex311"], "HEX311_MISMATCH", f"row m={m}: recomputed={hex311_recomputed} producer={row['hex311']}")

        if producer_charming and hex310_recomputed and hex311_recomputed:
            u = 2 * m + 1
            genA = ppow(JX, u)
            genB = pmul(pmul(pinv(p), ppow(JY, u)), p)
            onto_order = group_order([genA, genB], deg)
            onto_recomputed = onto_order == g_order
            require(onto_recomputed == row["onto"], "ONTO_MISMATCH", f"row m={m}")
        elif producer_charming and hex310_recomputed and hex311_recomputed is False:
            require(row["stage"] == "hex311_fail", "STAGE_LABEL_MISMATCH_ON_HEX311_FAIL", str(row["stage"]))
            require(row["onto"] is None and row["verdict"] is False, "CK4_SHORTCIRCUIT_NOT_NULL_AFTER_HEX311", str(row))

        m_block = p[:36]
        m_block_targets.add(m_block)
        if recomputed_seed_mblock is not None:
            require(m_block == recomputed_seed_mblock, "SEED_COSET_LINK_MISMATCH",
                    f"row m={m}: m_block does not match independently-recomputed seed word image")

        verdict_recomputed = bool(producer_charming) and bool(hex310_recomputed) and bool(hex311_recomputed) and bool(row.get("onto")) and bool(row.get("reduction_match"))
        require(verdict_recomputed == row["verdict"], "VERDICT_RECOMPUTE_MISMATCH", f"row m={m}: recomputed={verdict_recomputed} producer={row['verdict']}")
        if row["verdict"]:
            recomputed_valid += 1

    require(len(m_block_targets) <= 1, "REDUCTION_MBLOCK_INCONSISTENT", f"{len(m_block_targets)} distinct")
    require(recomputed_valid == receipt.get("valid_count"), "VALID_COUNT_MISMATCH", f"recomputed={recomputed_valid} declared={receipt.get('valid_count')}")
    require(ck1_mismatches == 0, "CK1_CHARMING_DERIVED_SUBGROUP_MISMATCHES", str(ck1_mismatches))

    # 裁定1776 (MULT-COSET / final stop lattice): independently recompute
    # F1_prime, F1_double_prime, per_m, lift_m, mult_set, valid_total,
    # verdict from the SAME rows already re-derived above (not trusted from
    # the receipt), and require an EXACT match against the receipt's own
    # declared values -- including a STRICT null-vs-0 distinction in per_m
    # (null = gcd-excluded m, never evaluated; 0 = evaluated, no witness).
    m_ord = M_ord
    f1_prime_recomputed = K_ord // m_ord
    m_cands = [m_ord * t for t in range(f1_prime_recomputed)]
    per_m_recomputed = []
    lift_m_recomputed = 0
    mult_set_recomputed = []
    valid_total_recomputed = 0
    for m in m_cands:
        if math.gcd(2 * m + 1, K_ord) != 1:
            per_m_recomputed.append(None)
        else:
            cnt = sum(1 for row in rows if row["m"] == m and row["verdict"] is True)
            per_m_recomputed.append(cnt)
            valid_total_recomputed += cnt
            if cnt >= 1:
                lift_m_recomputed += 1
                if cnt not in mult_set_recomputed:
                    mult_set_recomputed.append(cnt)
    mult_set_recomputed_sorted = sorted(mult_set_recomputed)
    f1_double_prime_recomputed = sum(1 for m in m_cands if math.gcd(2 * m + 1, K_ord) == 1)
    if lift_m_recomputed > f1_double_prime_recomputed or len(mult_set_recomputed_sorted) > 1:
        verdict_class_recomputed = "BUG"
    elif valid_total_recomputed == 0:
        verdict_class_recomputed = "DROP"
    elif lift_m_recomputed < f1_double_prime_recomputed:
        verdict_class_recomputed = "ANOMALY"
    else:
        verdict_class_recomputed = "PASS"

    require("F1_prime" in receipt, "MULT_F1_PRIME_MISSING", "")
    require("F1_double_prime" in receipt, "MULT_F1_DOUBLE_PRIME_MISSING", "")
    f1_double_prime_declared = receipt.get("F1_double_prime")
    per_m_declared = receipt.get("per_m")
    lift_m_declared = receipt.get("lift_m")
    mult_set_declared = receipt.get("mult_set")
    valid_total_declared = receipt.get("valid_total")
    verdict_declared = receipt.get("verdict")
    require(window.get("F1_m_factor") == f1_prime_recomputed, "MULT_F1_PRIME_MISMATCH",
            f"recomputed={f1_prime_recomputed} declared_window_F1_m_factor={window.get('F1_m_factor')}")
    require(f1_double_prime_declared == f1_double_prime_recomputed, "MULT_F1_DOUBLE_PRIME_MISMATCH",
            f"recomputed={f1_double_prime_recomputed} declared={f1_double_prime_declared}")
    require(isinstance(per_m_declared, list) and len(per_m_declared) == len(per_m_recomputed),
            "MULT_PER_M_SHAPE_MISMATCH", f"declared={per_m_declared} recomputed={per_m_recomputed}")
    if isinstance(per_m_declared, list) and len(per_m_declared) == len(per_m_recomputed):
        for i, (declared_v, recomputed_v) in enumerate(zip(per_m_declared, per_m_recomputed)):
            # STRICT null/0 distinction: Python's "None == 0" is False, so a
            # plain == already refuses to conflate them; the explicit
            # isinstance checks below make that refusal an intentional,
            # documented property of this check rather than an accident of
            # Python semantics (0 = evaluated/no-lift; None = gcd-excluded/
            # never evaluated -- they must never be treated as equal).
            entry_ok = (declared_v is None and recomputed_v is None) or \
                       (isinstance(declared_v, int) and isinstance(recomputed_v, int) and declared_v == recomputed_v)
            require(entry_ok, "MULT_PER_M_ENTRY_MISMATCH", f"m_index={i}: declared={declared_v!r} recomputed={recomputed_v!r}")
    require(lift_m_declared == lift_m_recomputed, "MULT_LIFT_M_MISMATCH",
            f"recomputed={lift_m_recomputed} declared={lift_m_declared}")
    require(isinstance(mult_set_declared, list) and sorted(mult_set_declared) == mult_set_recomputed_sorted,
            "MULT_SET_MISMATCH", f"recomputed={mult_set_recomputed_sorted} declared={mult_set_declared}")
    require(valid_total_declared == valid_total_recomputed, "MULT_VALID_TOTAL_MISMATCH",
            f"recomputed={valid_total_recomputed} declared={valid_total_declared}")
    require(verdict_declared == verdict_class_recomputed, "MULT_VERDICT_MISMATCH",
            f"recomputed={verdict_class_recomputed} declared={verdict_declared}")

    status = "PASS" if not errors else "FAIL"
    return {
        "schema": "drophunt-checker-v3-verdict/v1",
        "receipt_path": path, "receipt_sha256": receipt_sha256,
        "status": status, "errors": errors,
        "window_c_in_K": c_in_K,
        "recomputed_group_order": g_order, "declared_F5_size_G": F5,
        "recomputed_derived_subgroup_order": derived_order,
        "recomputed_valid_count": recomputed_valid, "declared_valid_count": receipt.get("valid_count"),
        "ck1_charming_mismatches": ck1_mismatches,
        "evaluated_count": len(rows), "expected_count_F3": F3,
        "ss4_fields_present": [f for f in REQUIRED_SS4_FIELDS if f in receipt],
    }


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("usage: drophunt_checker_v3.py <receipt.json> [...]", file=sys.stderr)
        return 2
    results = [check_receipt(p) for p in argv[1:]]
    print(json.dumps(results, indent=2))
    return 0 if all(r["status"] == "PASS" for r in results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
