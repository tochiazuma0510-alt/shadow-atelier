"""check_koubou158_completeness_d1_v2.py

Independent checker, v2: adds the same 5 falsifier-mandated repairs as
search/koubou158_completeness_d1_python_v2.py, applied independently (does
NOT import the producer or check_koubou158_completeness_d1_v1.py). See
that producer file's docstring for the full repair list; summarized here:
  1. PHAT_RELATORS require-checked against the frozen receipt (same SHA
     pin, re-verified independently in this file).
  2. REV_CATALOGUE self-consistency machine-proved (fresh implementation).
  3. Negative control replaced with the exponent-sum invariant theorem,
     checked over all 22 catalogue entries, independently re-derived.
  4. Direction wording corrected: psi: P4 -> Phat (not "theta: Phat->P4").
  5. steps-counter off-by-one fixed in this file's own search functions.
"""
from __future__ import annotations

import hashlib
import json
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

RECEIPT_PATH = ROOT / "ci" / "b345_157en_artifacts_32458556448" / "d972_b345_q3_chief_v1.json"
RECEIPT_SHA256 = "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72"
RECEIPT_BYTES = 231570

THETA_PRIME: dict[int, list[int]] = {
    1: [-1], 4: [-2], 6: [-3],
    2: [1, 2, -4, -2, -1],
    5: [2, 3, -5, -3, -2],
    3: [1, 2, 4, -2, 3, 5, -6, -5, -3, 2, -4, -2, -1],
}

PFP_RELATORS: list[list[int]] = [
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

PHAT_RELATORS: list[list[int]] = [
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

REV_CATALOGUE: dict[tuple[int, int], list[int]] = {
    (1, 3): [-5, 3, 5],
    (1, 5): [-5, -3, 5, 3, 5],
    (1, 6): [6],
    (2, 3): [-6, 3, 6],
    (2, 5): [-6, -3, 6, 3, 5, -3, -6, 3, 6],
    (2, 6): [-6, -3, 6, 3, 6],
    (4, 3): [3],
    (4, 5): [-6, 5, 6],
    (4, 6): [-6, -5, 6, 5, 6],
    (1, 2): [-4, 2, 4],
    (1, 4): [-4, -2, 4, 2, 4],
}


def require(condition: Any, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def sha_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def freely_reduce(word: list[int]) -> list[int]:
    stack: list[int] = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return stack


def invert(word: list[int]) -> list[int]:
    return [-x for x in reversed(word)]


def concat_reduced(*parts: list[int]) -> list[int]:
    out: list[int] = []
    for p in parts:
        out.extend(p)
    return freely_reduce(out)


def apply_substitution(word: list[int], images: dict[int, list[int]]) -> list[int]:
    acc: list[int] = []
    for letter in word:
        idx = abs(letter)
        chunk = images[idx] if letter > 0 else invert(images[idx])
        acc = freely_reduce(acc + chunk)
    return acc


###############################################################################
# Repair 1: independent receipt re-check.
###############################################################################

def verify_phat_relators_against_receipt() -> dict[str, Any]:
    require(RECEIPT_PATH.is_file(), f"receipt missing: {RECEIPT_PATH}")
    require(RECEIPT_PATH.stat().st_size == RECEIPT_BYTES, "receipt byte-size pin drift")
    got_sha = sha_file(RECEIPT_PATH)
    require(got_sha == RECEIPT_SHA256, f"receipt SHA pin drift: got={got_sha}")
    receipt = json.loads(RECEIPT_PATH.read_text(encoding="utf-8"))
    pb4 = receipt["formulas"]["presentations"]["PB4"]
    require(pb4["labels"] == ["a12", "a13", "a14", "a23", "a24", "a34"], "labels drift")
    receipt_relations = pb4["relations"]
    require(len(receipt_relations) == 11, "relation count drift")
    all_match = True
    for mine, theirs in zip(PHAT_RELATORS, receipt_relations):
        if mine != theirs:
            all_match = False
    return {"receipt_sha256": RECEIPT_SHA256, "all_11_relators_match_receipt": all_match}


def build_fwd_catalogue() -> dict[tuple[int, int], list[int]]:
    catalogue: dict[tuple[int, int], list[int]] = {}
    for relator in PHAT_RELATORS:
        g = -relator[0]
        h = relator[1]
        if relator[2] != g:
            raise ValueError(f"unexpected relator shape: {relator}")
        w_inv = relator[3:]
        w = invert(w_inv)
        catalogue[(g, h)] = w
    return catalogue


FWD_CATALOGUE = build_fwd_catalogue()


###############################################################################
# Repair 2: REV self-consistency, independent implementation.
###############################################################################

def verify_rev_catalogue_self_consistent() -> dict[str, Any]:
    all_ok = True
    per_entry = {}
    for (g, h), w_prime in REV_CATALOGUE.items():
        images_for_g = {hh: FWD_CATALOGUE[(gg, hh)] for (gg, hh) in FWD_CATALOGUE if gg == g}
        got = apply_substitution(w_prime, images_for_g)
        ok = (got == [h])
        all_ok = all_ok and ok
        per_entry[f"({g},{h})"] = {"got": got, "expected": [h], "match": ok}
    return {"per_entry": per_entry, "all_11_match": all_ok}


###############################################################################
# Repair 3: abelianization invariant, independent implementation.
###############################################################################

def exponent_sum(word: list[int], n: int = 6) -> list[int]:
    vec = [0] * n
    for letter in word:
        vec[abs(letter) - 1] += 1 if letter > 0 else -1
    return vec


def unit_vector(h: int, n: int = 6) -> list[int]:
    vec = [0] * n
    vec[h - 1] = 1
    return vec


def verify_22_rules_preserve_abelianization() -> dict[str, Any]:
    fwd_ok = all(exponent_sum(w) == unit_vector(h) for (g, h), w in FWD_CATALOGUE.items())
    rev_ok = all(exponent_sum(w) == unit_vector(h) for (g, h), w in REV_CATALOGUE.items())
    return {"fwd_all_match": fwd_ok, "rev_all_match": rev_ok,
            "all_22_rules_preserve_abelianization": fwd_ok and rev_ok}


def negative_control_examples() -> dict[str, Any]:
    examples = {}
    for name, word in [("a12_alone", [1]), ("a12_squared", [1, 1])]:
        exp = exponent_sum(word)
        nonzero = any(x != 0 for x in exp)
        examples[name] = {"word": word, "exponent_sum": exp, "nonzero": nonzero}
    return {"examples": examples,
            "all_examples_provably_nontrivial": all(e["nonzero"] for e in examples.values())}


###############################################################################
# Step (a): triangle inversion, independent (already fixed in v1's own
# development -- see checker v1's docstring history), reused here.
###############################################################################

def derive_v_and_verify() -> dict[str, Any]:
    v: dict[int, list[int]] = {}
    v[1] = [-1]
    v[2] = [-4]
    v[3] = [-6]
    prefix4 = concat_reduced(v[1], v[2])
    v[4] = concat_reduced(invert(prefix4), [-2], prefix4)
    prefix5 = concat_reduced(v[2], v[3])
    v[5] = concat_reduced(invert(prefix5), [-5], prefix5)
    c_v = concat_reduced(v[1], v[2], v[4], invert(v[2]), v[3], v[5])
    v[6] = concat_reduced(invert(c_v), [-3], c_v)

    per_k = {}
    all_ok = True
    for k in range(1, 7):
        got = apply_substitution(v[k], THETA_PRIME)
        ok = (got == [k])
        all_ok = all_ok and ok
        per_k[k] = {"v_k": v[k], "theta_prime_of_v_k": got, "expected": [k], "match": ok}
    return {"v": v, "per_k": per_k, "all_6_match": all_ok}


def build_words(v: dict[int, list[int]]) -> dict[str, list[int]]:
    words: dict[str, list[int]] = {}
    for i, r in enumerate(PFP_RELATORS, start=1):
        words[f"core_{i}"] = apply_substitution(r, v)
    for i in range(1, 7):
        w_i_of_v = apply_substitution(THETA_PRIME[i], v)
        words[f"canary_{i}"] = concat_reduced([-i], w_i_of_v)
    return words


###############################################################################
# PC-1 search, independent strategy (greedy + bounded BFS fallback), with
# repair 5 (steps off-by-one) applied.
###############################################################################

def rewrite_moves(word: list[int]) -> list[list[int]]:
    out: list[list[int]] = []
    n = len(word)
    for i in range(n - 1):
        x, y = word[i], word[i + 1]
        before, after = word[:i], word[i + 2:]
        if x > 0 and y > 0 and (y, x) in FWD_CATALOGUE:
            out.append(freely_reduce(before + [y] + FWD_CATALOGUE[(y, x)] + after))
        if x < 0 and y > 0 and (-x, y) in FWD_CATALOGUE:
            out.append(freely_reduce(before + FWD_CATALOGUE[(-x, y)] + [x] + after))
        if x < 0 and y > 0 and (y, -x) in FWD_CATALOGUE:
            out.append(freely_reduce(before + [y] + invert(FWD_CATALOGUE[(y, -x)]) + after))
        if x < 0 and y < 0 and (-x, -y) in FWD_CATALOGUE:
            out.append(freely_reduce(before + invert(FWD_CATALOGUE[(-x, -y)]) + [x] + after))
        if x > 0 and y > 0 and (x, y) in REV_CATALOGUE:
            out.append(freely_reduce(before + REV_CATALOGUE[(x, y)] + [x] + after))
        if x > 0 and y < 0 and (x, -y) in REV_CATALOGUE:
            out.append(freely_reduce(before + invert(REV_CATALOGUE[(x, -y)]) + [x] + after))
        if x > 0 and y < 0 and (-y, x) in REV_CATALOGUE:
            out.append(freely_reduce(before + [y] + REV_CATALOGUE[(-y, x)] + after))
        if x < 0 and y < 0 and (-y, -x) in REV_CATALOGUE:
            out.append(freely_reduce(before + [y] + invert(REV_CATALOGUE[(-y, -x)]) + after))
    return out


def greedy_reduce(word: list[int], max_rounds: int = 5000) -> dict[str, Any]:
    word = freely_reduce(word)
    rounds = 0
    while rounds < max_rounds:
        if not word:
            return {"reduced_to_empty": True, "final_word": [], "rounds": rounds}
        moves = rewrite_moves(word)
        shorter = [m for m in moves if len(m) < len(word)]
        if shorter:
            word = min(shorter, key=len)
            rounds += 1
            continue
        bfs_result = _bounded_bfs(word, width_cap=4000, depth_cap=60)
        if bfs_result["reduced_to_empty"]:
            # repair 5: the BFS found a path of >=1 move(s) to empty.
            return {"reduced_to_empty": True, "final_word": [],
                    "rounds": rounds + max(1, bfs_result.get("depth_used", 1)), "via": "bfs_fallback"}
        if bfs_result["final_word"] != word and len(bfs_result["final_word"]) < len(word):
            word = bfs_result["final_word"]
            rounds += 1
            continue
        return {"reduced_to_empty": False, "final_word": word, "rounds": rounds, "stalled": True}
    return {"reduced_to_empty": False, "final_word": word, "rounds": rounds, "round_cap_reached": True}


def _bounded_bfs(word: list[int], width_cap: int, depth_cap: int) -> dict[str, Any]:
    frontier = [word]
    visited = {tuple(word)}
    best = word
    for depth in range(1, depth_cap + 1):
        next_frontier: list[list[int]] = []
        for current in frontier:
            if not current:
                return {"reduced_to_empty": True, "final_word": [], "depth_used": depth - 1}
            for cand in rewrite_moves(current):
                t = tuple(cand)
                if t not in visited:
                    visited.add(t)
                    if not cand:
                        # repair 5: this cand is reached by ONE move from
                        # `current`, which is `depth` moves from `word`.
                        return {"reduced_to_empty": True, "final_word": [], "depth_used": depth}
                    if len(cand) < len(best):
                        best = cand
                    next_frontier.append(cand)
        if not next_frontier:
            break
        next_frontier.sort(key=len)
        frontier = next_frontier[:width_cap]
    return {"reduced_to_empty": False, "final_word": best}


def selftest() -> dict[str, Any]:
    per_relator = []
    all_ok = True
    for i, r in enumerate(PHAT_RELATORS, start=1):
        res = greedy_reduce(r)
        ok = res["reduced_to_empty"]
        all_ok = all_ok and ok
        per_relator.append({"index": i, "reduced_to_empty": ok, "rounds": res.get("rounds")})
    neg = negative_control_examples()
    return {
        "all_11_relators_reduce_to_empty": all_ok,
        "per_relator": per_relator,
        "negative_control": neg,
        "bidirectional_pass": all_ok and neg["all_examples_provably_nontrivial"],
    }


def main() -> int:
    receipt_check = verify_phat_relators_against_receipt()
    rev_check = verify_rev_catalogue_self_consistent()
    abelian_check = verify_22_rules_preserve_abelianization()

    step_a = derive_v_and_verify()
    v = step_a["v"]

    words = build_words(v)
    core = {k: w for k, w in words.items() if k.startswith("core_")}
    canary = {k: w for k, w in words.items() if k.startswith("canary_")}

    free_results = {k: {"word": w, "empty": len(w) == 0} for k, w in words.items()}
    core_free = {k: r["empty"] for k, r in free_results.items() if k.startswith("core_")}
    canary_free = {k: r["empty"] for k, r in free_results.items() if k.startswith("canary_")}

    st = selftest()

    core_residue = {k: w for k, w in core.items() if len(w) > 0}
    canary_residue = {k: w for k, w in canary.items() if len(w) > 0}
    residue_results: dict[str, Any] = {}
    for k, w in {**core_residue, **canary_residue}.items():
        residue_results[k] = greedy_reduce(w)

    core_established = all(core_free[k] or residue_results.get(k, {}).get("reduced_to_empty", False) for k in core)
    canary_established = all(canary_free[k] or residue_results.get(k, {}).get("reduced_to_empty", False) for k in canary)

    step_a_pass = step_a["all_6_match"]
    step_b_pass = canary_established
    step_c_pass = core_established
    step_d_pass = st["bidirectional_pass"]

    all_pass = (step_a_pass and step_b_pass and step_c_pass and step_d_pass
               and receipt_check["all_11_relators_match_receipt"]
               and rev_check["all_11_match"]
               and abelian_check["all_22_rules_preserve_abelianization"])

    cert: dict[str, Any] = {
        "schema": "koubou158-completeness-d1-checker/v2",
        "checker": "crosscheck/check_koubou158_completeness_d1_v2.py",
        "producer_cert_under_check": "search/certs/koubou158_completeness_d1_v3.2_20260822.json",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "repairs_applied": [
            "1_phat_relators_receipt_check", "2_rev_catalogue_self_consistency",
            "3_abelianization_invariant_negative_control",
            "4_direction_wording_psi_P4_to_Phat", "5_steps_counter_offbyone",
        ],
        "repair_1_receipt_check": receipt_check,
        "repair_2_rev_self_consistency": rev_check,
        "repair_3_abelianization_invariant": abelian_check,
        "repair_4_direction_note": "the map established by the core check "
            "(step_c: R_j(v(a)) = 1 in Phat) is psi: P4 -> Phat "
            "(Pfp generators F_k -> v_k(a)), not 'theta: Phat -> P4'.",
        "step_a_w_then_v": {"per_k": {str(k): row for k, row in step_a["per_k"].items()},
                            "all_6_match": step_a_pass},
        "step_b_canary_closure_words": {"per_word": {k: free_results[k] for k in canary},
                                        "all_6_established": step_b_pass},
        "step_c_core_words": {"per_word": {k: free_results[k] for k in core},
                              "all_11_established": step_c_pass},
        "step_d_bidirectional_selftest": st,
        "all_pass": all_pass,
        "verdict": "PASS (D1 v3.2 independently cross-checked, 5 repairs verified)" if all_pass else "FAIL / DISAGREEMENT",
        "grade": "cross-checked (independent second system); not 'verified'.",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "crosscheck" / f"check_koubou158_completeness_d1_v2_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    assert readback == text, "checked-write readback mismatch"

    print(f"CHECK_D1_V2 output={out_path.as_posix()}")
    print(f"  repair1_receipt={receipt_check['all_11_relators_match_receipt']}")
    print(f"  repair2_rev={rev_check['all_11_match']}")
    print(f"  repair3_abelianization={abelian_check['all_22_rules_preserve_abelianization']}")
    print(f"  step_a={step_a_pass} step_b={step_b_pass} step_c={step_c_pass} step_d={step_d_pass}")
    print(f"  ALL_PASS={all_pass}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
