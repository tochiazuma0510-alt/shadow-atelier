"""koubou158_stoch_eval_v1.py

Lane koubou158-stoch-v0, base infrastructure #1 (commander instruction,
implementer work order 2026-08-2x): evaluation harness for a stochastic
witness-search leg, built ahead of the mathematician's family/score/move-set
design (that design is being drafted separately; this module is designed to
be design-independent plumbing that the real score can be dropped into).

WHAT THIS COMPUTES
-------------------
Given a candidate correction (in one of two input shapes, see
normalize_candidate below) this module computes a PROVISIONAL "partial
elimination score" against the qstar/obstruction support of the frozen
157en receipt:

    ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json
    sha256 = 54e795e0411af5cc5194ebad10235363e16623f06a4e11db475e638fcb783135

PROVISIONAL SCORE DEFINITION (per work order -- explicitly a placeholder,
"数学者設計で差し替え前提", flagged in every cert this module writes):

    Let O be the obstruction/qstar support vector: the receipt's own
    directed_base_support.occurrences array, read as an F3 (mod 3)
    SparseVector over VectorKey = (component, EKey) exactly as
    search/d972_b345_seedspan_triple4_v1.py's own Fox-gradient machinery
    represents such vectors (add_term/SparseVector/VectorKey types, reused
    unmodified -- see build_obstruction_vector). O is aggregated (duplicate
    keys summed mod 3, zero entries dropped) and only its nonzero support
    is used.

    Let C be a candidate correction, normalized to the same SparseVector
    shape (see normalize_candidate).

        score(C) = |{ k in support(O) : (O[k] + C[k]) mod 3 == 0 }|
                   -------------------------------------------------
                              |support(O)|

    i.e. "the fraction of the obstruction vector's nonzero components that
    are eliminated after applying the candidate" -- verbatim the definition
    in the work order. Whether elimination should be O+C==0 (additive
    cancellation, used here) or some other combination is exactly the kind
    of choice left to the mathematician's eventual design; this module
    documents the choice it made and is built so that choice is a single
    isolated function (score_candidate) to swap out later.

CANDIDATE INPUT SHAPES (also placeholders; both produce a SparseVector via
normalize_candidate)
---------------------------------------------------------------------------
  (a) "vector" terms: {"component": int, "element_hex": str (154-byte E4
      blob, hex), "coefficient": int}. This is a direct E4-element-
      coefficient vector, and is also the shape search/koubou158_stoch_rng_v1.py
      moves operate on (coeff_change / translate_swap), so a walked state
      from that module can be fed straight into score_candidate here.
  (b) "word_context" terms: {"word": [signed ints over letters 1,2],
      "left_hex": str, "right_hex": str, "component": int,
      "coefficient": int (optional, default 1)}. The element is built by
      e4.eval(word, [left_image, right_image]) -- the exact context-
      substitution mechanism already used by search/koubou158_ladder_s0_v1.py
      (108-seed / 31-context replay) and by MatchedQuotient.eval itself.
      This is the "{x,y} word + context pair" shape named in the work
      order.

INTERFACE EXTENSION (commander instruction, mid-task, division-of-labor
principles for the stochastic leg's design):
  (i) hill-climbing over LARGE word length L is this lane's job; SAT
      exhaustively covers small L with proof, so the stochastic leg must
      not compete on the same L (the L boundary is set operationally by
      the commander at run time -- nothing in this module hardcodes it).
  (ii) quotient-guidance is NOT a heuristic initializer -- it is a HARD
      CONSTRAINT: the quotient Xbar's defining equations restrict the
      search space itself (3^108 -> 3^dim(Xbar)), i.e. the candidate
      space a mover walks over should be confined to a fibre of the
      quotient solution, not merely scored favorably near one.
  (iii) the score definition proper still waits on the mathematician's
      main design chapter (stochastic_witness_search_design_v1); this
      harness's public evaluation entry point is extended NOW to a
      2-output shape -- (partial-elimination score, quotient-consistency
      flag) -- so real quotient constraints can be wired in later without
      another interface change. See evaluate_candidate() and
      check_quotient_constraints() below. No real Xbar constraint set is
      wired in yet: the 157en receipt only exposes the affine system's
      DIMENSIONS (initial_target.affine_system: variables=108, rank=54,
      nullity=54, consistent=False for target6) and a row_space_sha256 --
      not the raw 33,687 equations themselves (capped/hashed-only in this
      receipt) -- so quotient_consistent is reported as None
      ("not wired, no constraint set supplied") until the mathematician's
      design specifies how Xbar's equations are to be recovered/consumed.

REUSE, NOT REIMPLEMENTATION
-----------------------------
All E4 arithmetic (MatchedQuotient, PcCollector, EKey pack/unpack, F3
SparseVector add_term) is imported from search/d972_b345_seedspan_triple4_v1.py
and used as-is (pinned by sha256, loaded the same way
search/koubou158_ladder_s0_v1.py does it). This module adds no new group-
theoretic arithmetic of its own.

Self-test / expected runtime: pure Python, no GAP. Reconstructing E3/E4
from the 157en receipt's co-bundled q3_chief data plus scoring three small
synthetic candidates. Expected wall time under 10 seconds. Run directly:
    python search/koubou158_stoch_eval_v1.py
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "search"))
import koubou158_stoch_rng_v1 as stoch_rng  # noqa: E402  (sibling base-infra module, item 2 of this work order)

SCHEMA = "koubou158-stoch-eval/v1"
LANE = "koubou158-stoch-v0"

# Same pins as search/koubou158_ladder_s0_v1.py (same frozen 157en receipt).
COLGEN_RECEIPT = Path("ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json")
COLGEN_RECEIPT_SHA = "54e795e0411af5cc5194ebad10235363e16623f06a4e11db475e638fcb783135"
COLGEN_RECEIPT_BYTES = 14603356

Q3_CHIEF = Path("ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json")

SEEDSPAN_MODULE = Path("search/d972_b345_seedspan_triple4_v1.py")
SEEDSPAN_MODULE_SHA = "fe18fc31fdf3f9416ebb829112ccbd514c27e6a8d30fe24691842865277a0b29"
SEEDSPAN_MODULE_BYTES = 535219


def require(condition: Any, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def sha_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def authenticate() -> dict[str, dict[str, Any]]:
    rows: dict[str, dict[str, Any]] = {}
    checks = {
        "157en_target6_dual_colgen_v2_receipt": (COLGEN_RECEIPT, COLGEN_RECEIPT_SHA, COLGEN_RECEIPT_BYTES),
        "seedspan_triple4_v1_module": (SEEDSPAN_MODULE, SEEDSPAN_MODULE_SHA, SEEDSPAN_MODULE_BYTES),
    }
    for name, (path, digest, size) in checks.items():
        full = ROOT / path
        require(full.is_file(), f"koubou158 stoch-eval pin missing file: {name}")
        require(full.stat().st_size == size, f"koubou158 stoch-eval pin byte drift: {name}")
        got = sha_file(full)
        require(got == digest, f"koubou158 stoch-eval pin SHA drift: {name} got={got}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    q3_full = ROOT / Q3_CHIEF
    require(q3_full.is_file(), "koubou158 stoch-eval: q3_chief receipt missing next to 157en receipt")
    rows["157en_q3_chief_receipt"] = {"path": Q3_CHIEF.as_posix(),
                                      "sha256": sha_file(q3_full), "bytes": q3_full.stat().st_size}
    return rows


def load_seedspan() -> Any:
    spec = importlib.util.spec_from_file_location(
        "_koubou158_stoch_seedspan_triple4_v1", ROOT / SEEDSPAN_MODULE)
    require(spec is not None and spec.loader is not None, "seedspan module spec")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


###############################################################################
# EKey pack/unpack (thin wrapper: the 154-byte blob convention used
# throughout the receipt -- perm bytes then pc bytes -- matches
# MatchedQuotient's own value[0]+value[1] concatenation, see
# search/koubou158_ladder_s0_v1.py blob_hex()).
###############################################################################


def unpack_element(e4: Any, element_hex: str) -> Any:
    blob = bytes.fromhex(element_hex)
    require(len(blob) == e4.degree + e4.pc.n,
            f"element blob width: got {len(blob)}, want {e4.degree + e4.pc.n}")
    return blob[:e4.degree], blob[e4.degree:]


def pack_element(value: Any) -> str:
    return (value[0] + value[1]).hex()


###############################################################################
# Obstruction/qstar support vector, from the receipt's own raw occurrences.
###############################################################################


def build_obstruction_vector(colgen: dict[str, Any], e4: Any, seedspan: Any) \
        -> tuple[dict[Any, int], dict[str, Any]]:
    dbs = colgen["directed_base_support"]
    occurrences = dbs["occurrences"]
    require(dbs["occurrence_count"] == len(occurrences),
            "directed_base_support occurrence_count drift")
    vector: dict[Any, int] = {}
    for row in occurrences:
        element = unpack_element(e4, row["element_hex"])
        key = (int(row["component"]), element)
        seedspan.add_term(vector, key, int(row["coefficient"]))
    meta = {
        "raw_occurrence_count": len(occurrences),
        "aggregated_nonzero_support_count": len(vector),
        "source": "directed_base_support.occurrences (157en receipt, raw, "
                  "re-aggregated mod 3 by this module -- NOT read off any "
                  "receipt summary boolean/hash)",
    }
    return vector, meta


###############################################################################
# Candidate normalization (both input shapes -> SparseVector).
###############################################################################


def normalize_candidate(candidate: Any, e4: Any, seedspan: Any) -> dict[Any, int]:
    if isinstance(candidate, dict) and "terms" in candidate:
        terms = candidate["terms"]
    elif isinstance(candidate, list):
        terms = candidate
    else:
        raise ValueError("candidate must be a list of terms, or {'terms': [...]}")
    vector: dict[Any, int] = {}
    for term in terms:
        component = int(term["component"])
        coefficient = int(term.get("coefficient", 1))
        if "element_hex" in term:
            element = unpack_element(e4, term["element_hex"])
        elif "word" in term:
            left = unpack_element(e4, term["left_hex"])
            right = unpack_element(e4, term["right_hex"])
            element = e4.eval(term["word"], [left, right])
        else:
            raise ValueError("candidate term needs element_hex, or word+left_hex+right_hex")
        seedspan.add_term(vector, (component, element), coefficient)
    return vector


###############################################################################
# Score: fraction of obstruction support eliminated by the candidate.
###############################################################################


def score_candidate(obstruction: dict[Any, int], candidate: dict[Any, int]) -> dict[str, Any]:
    support_keys = list(obstruction.keys())
    total = len(support_keys)
    require(total > 0, "score_candidate: empty obstruction support")
    canceled = 0
    detail = []
    for key in support_keys:
        component, element = key
        before = obstruction[key]
        after = (before + candidate.get(key, 0)) % 3
        ok = (after == 0)
        canceled += int(ok)
        detail.append({
            "component": component,
            "element_hex": pack_element(element),
            "before_coefficient": before,
            "after_coefficient": after,
            "eliminated": ok,
        })
    score = canceled / total
    return {
        "score": score,
        "support_count": total,
        "canceled_count": canceled,
        "detail": detail,
    }


###############################################################################
# Quotient-consistency hard-constraint hook (structural placeholder).
#
# Per commander instruction: quotient-guidance must eventually act as a
# HARD CONSTRAINT on the search space (a fibre restriction), not just a
# scoring nudge. That fibre-restriction machinery belongs in the move/walk
# layer (search/koubou158_stoch_rng_v1.py), not here; this module's job is
# only the two-output evaluation interface. check_quotient_constraints
# below is the general-purpose linear-constraint checker that will consume
# whatever constraint set the mathematician's Xbar design eventually
# supplies (schema: a list of linear functionals over the same
# (component, element_hex)-keyed coordinate space as the obstruction/
# candidate vectors, each required to equal a target value mod 3). With no
# constraint set supplied (quotient_constraints=None, the only case
# exercised so far -- see module docstring), it returns quotient_consistent
# = None, meaning "not evaluated, no constraint set wired in yet", which is
# a distinct, non-silent value from True/False.
###############################################################################


def check_quotient_constraints(candidate: dict[Any, int],
                               quotient_constraints: list[dict[str, Any]] | None,
                               e4: Any) -> dict[str, Any]:
    if quotient_constraints is None:
        return {
            "quotient_consistent": None,
            "constraint_count": 0,
            "note": "no quotient constraint set supplied -- placeholder, "
                    "pending mathematician's Xbar design "
                    "(stochastic_witness_search_design_v1)",
        }
    violations = []
    for idx, constraint in enumerate(quotient_constraints):
        target = int(constraint.get("target", 0)) % 3
        total = 0
        for term in constraint["terms"]:
            component = int(term["component"])
            coeff = int(term.get("coefficient", 1))
            element = unpack_element(e4, term["element_hex"])
            total = (total + coeff * candidate.get((component, element), 0)) % 3
        if total != target:
            violations.append({"constraint_index": idx, "computed": total, "target": target})
    return {
        "quotient_consistent": len(violations) == 0,
        "constraint_count": len(quotient_constraints),
        "violations": violations,
        "note": "checked against the supplied quotient_constraints list "
                "(linear functionals over the candidate's (component, "
                "element_hex) coordinates, mod 3)",
    }


def evaluate_candidate(obstruction: dict[Any, int], candidate: dict[Any, int],
                       e4: Any, quotient_constraints: list[dict[str, Any]] | None = None) \
        -> dict[str, Any]:
    """Public 2-output evaluation entry point: partial-elimination score
    plus quotient-consistency flag (see module docstring interface-
    extension note). This is the intended call site for the walk layer.
    """
    elimination = score_candidate(obstruction, candidate)
    quotient = check_quotient_constraints(candidate, quotient_constraints, e4)
    return {
        "score": elimination["score"],
        "support_count": elimination["support_count"],
        "canceled_count": elimination["canceled_count"],
        "detail": elimination["detail"],
        "quotient_consistent": quotient["quotient_consistent"],
        "quotient_consistency_detail": quotient,
    }


###############################################################################
# Self-test.
###############################################################################


def negate_vector_as_terms(vector: dict[Any, int]) -> list[dict[str, Any]]:
    """Exact-cancellation candidate: -O as a 'vector' shape candidate."""
    return [
        {"component": component, "element_hex": pack_element(element),
         "coefficient": (3 - coeff) % 3}
        for (component, element), coeff in vector.items()
    ]


def main(argv: list[str] | None = None) -> int:
    provenance = authenticate()
    seedspan = load_seedspan()

    colgen = json.loads((ROOT / COLGEN_RECEIPT).read_text(encoding="utf-8"))
    q3_data = json.loads((ROOT / Q3_CHIEF).read_text(encoding="utf-8"))
    e3, e4, extra = seedspan.reconstruct_quotients(q3_data)

    obstruction, obstruction_meta = build_obstruction_vector(colgen, e4, seedspan)

    affine_system = colgen["initial_target"]["affine_system"]
    quotient_dimension_context = {
        "variables": affine_system["variables"],
        "rank": affine_system["rank"],
        "nullity": affine_system["nullity"],
        "consistent": affine_system["consistent"],
        "row_space_sha256": affine_system["row_space_sha256"],
        "note": "informative only, from the receipt's own affine_system "
                "block; the raw 33,687 equations are not stored in this "
                "receipt (row-space is hashed, not serialized), so no "
                "quotient_constraints list is derivable from it yet -- "
                "quotient_consistent below is None in every self-test",
    }

    # --- self-test candidate 1: identity/no-op correction -> baseline score 0.0
    empty_candidate = normalize_candidate([], e4, seedspan)
    empty_result = evaluate_candidate(obstruction, empty_candidate, e4)
    require(empty_result["score"] == 0.0,
            f"self-test: identity candidate must score 0.0, got {empty_result['score']}")
    require(empty_result["quotient_consistent"] is None,
            "self-test: quotient_consistent must be None with no constraint set supplied")

    # --- self-test candidate 2: exact cancellation -> score 1.0
    # NOTE ON SCOPE: the work order's example ("157dp candidate 124 の補正が
    # 旧段の残差を消す事実") was searched for under that name in ci/ and
    # search/ (git log, grep across search/sol/docs/ci) and NOT found --
    # "157dp" in this repo (ci/b345_157dp_artifacts_32171982444/,
    # sol/luna_task_157dp_b34_a5_selected_lift.md) is a B34/A5-selected-lift
    # task, unrelated to the B345 target6 dual-colgen/E4 obstruction support
    # this eval harness scores against. Rather than guess at an unlocated
    # artifact, this self-test instead builds its "known complete solution"
    # directly and deterministically from the pinned 157en receipt's own
    # real obstruction data: the exact negation of the aggregated support
    # vector O (computed above from real directed_base_support.occurrences,
    # not fabricated numbers). This is flagged here and in the cert as a
    # SUBSTITUTE calibration case pending confirmation from the mathematician
    # of what the intended "157dp candidate 124" reference actually is.
    exact_candidate_terms = negate_vector_as_terms(obstruction)
    exact_candidate = normalize_candidate(exact_candidate_terms, e4, seedspan)
    exact_result = evaluate_candidate(obstruction, exact_candidate, e4)
    require(exact_result["score"] == 1.0,
            f"self-test: exact-cancellation candidate must score 1.0, got {exact_result['score']}")

    # --- self-test candidate 3: partial cancellation (first half of the
    # support, deterministic order) -> score strictly between 0 and 1,
    # exactly matching the elimination fraction.
    ordered_keys = sorted(obstruction.keys(), key=lambda k: (k[0], pack_element(k[1])))
    half = len(ordered_keys) // 2
    require(half >= 1, "self-test: obstruction support too small for a partial case")
    partial_terms = [
        {"component": component, "element_hex": pack_element(element),
         "coefficient": (3 - obstruction[(component, element)]) % 3}
        for (component, element) in ordered_keys[:half]
    ]
    partial_candidate = normalize_candidate(partial_terms, e4, seedspan)
    partial_result = evaluate_candidate(obstruction, partial_candidate, e4)
    expected_partial_score = half / len(ordered_keys)
    require(partial_result["score"] == expected_partial_score,
            f"self-test: partial candidate must score {expected_partial_score}, "
            f"got {partial_result['score']}")
    require(all(r["quotient_consistent"] is None
               for r in (empty_result, exact_result, partial_result)),
            "self-test: quotient_consistent must be None in all cases (no constraint set wired)")

    # --- RNG/move base-infra self-test (search/koubou158_stoch_rng_v1.py,
    # work order item 2): walk the exact-cancellation candidate's term list
    # with the deterministic RNG for a fixed number of steps, then
    # independently re-derive the RNG from the same seed_label and verify
    # every proposed move and resulting state hash reproduces exactly.
    rng_seed_label = "koubou158-stoch-rng-v1/selftest/exact_candidate_walk"
    rng_walk = stoch_rng.run_walk(rng_seed_label, exact_candidate_terms, 40)
    rng_replay = stoch_rng.replay_and_verify(rng_seed_label, exact_candidate_terms, rng_walk["log"])
    require(rng_replay["all_steps_reproduced"],
            f"self-test: RNG walk must be exactly replayable from seed, mismatches={rng_replay['mismatches']}")
    require(rng_replay["final_state_sha256"] == rng_walk["final_state_sha256"],
            "self-test: RNG replay final state hash must match the original walk")

    all_pass = True  # all require()s above already enforce PASS/raise

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "lane": LANE,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "koubou158 implementer work order 2026-08-2x "
                       "(確率的 witness 探索脚の基盤実装, item 1+4): "
                       "search/koubou158_stoch_eval_v1.py + this self-test",
        "status_note": "PROVISIONAL / PLACEHOLDER SCORE -- see module "
                       "docstring. The score definition, both candidate "
                       "input shapes, and the elimination-condition choice "
                       "(O+C==0 mod 3) are all placeholders pending the "
                       "mathematician's family/score/move-set design; this "
                       "cert calibrates the placeholder, not a final result.",
        "interface_extension_note": "evaluate_candidate() now returns a "
                                    "2-output shape (score, "
                                    "quotient_consistent) per commander "
                                    "instruction mid-task: quotient-"
                                    "guidance is to be a HARD CONSTRAINT on "
                                    "the search space eventually, not a "
                                    "score nudge; that fibre-restriction "
                                    "belongs in the walk layer "
                                    "(search/koubou158_stoch_rng_v1.py), "
                                    "not here. No quotient_constraints set "
                                    "is wired in yet (see "
                                    "quotient_dimension_context below), so "
                                    "quotient_consistent is None in every "
                                    "self-test case -- a distinct, "
                                    "non-silent placeholder value.",
        "quotient_dimension_context": quotient_dimension_context,
        "scope_deviation_note": "work order named '157dp candidate 124' as "
                                "the self-test's known-complete-solution "
                                "example; that artifact/name was not "
                                "located in this repo (see comment above "
                                "negate_vector_as_terms call in main()). "
                                "This self-test substitutes an exact-"
                                "cancellation candidate built from the "
                                "pinned 157en receipt's own real "
                                "directed_base_support data instead. "
                                "Flagging for mathematician/commander "
                                "confirmation.",
        "input_provenance": provenance,
        "obstruction_vector": obstruction_meta,
        "self_tests": {
            "identity_candidate": {
                "candidate_term_count": 0,
                "score": empty_result["score"],
                "expected_score": 0.0,
                "quotient_consistent": empty_result["quotient_consistent"],
                "pass": empty_result["score"] == 0.0,
                "note": "baseline: no-op correction eliminates nothing",
            },
            "exact_cancellation_candidate": {
                "candidate_term_count": len(exact_candidate_terms),
                "score": exact_result["score"],
                "expected_score": 1.0,
                "quotient_consistent": exact_result["quotient_consistent"],
                "pass": exact_result["score"] == 1.0,
                "note": "candidate = -O (exact negation of the receipt's "
                        "own aggregated obstruction vector); substitute "
                        "for the unlocated '157dp candidate 124' example, "
                        "see scope_deviation_note",
            },
            "partial_cancellation_candidate": {
                "candidate_term_count": len(partial_terms),
                "eliminated_key_count": half,
                "total_support_count": len(ordered_keys),
                "score": partial_result["score"],
                "expected_score": expected_partial_score,
                "quotient_consistent": partial_result["quotient_consistent"],
                "pass": partial_result["score"] == expected_partial_score,
                "note": "candidate cancels exactly the first half "
                        "(deterministic sort order) of the support keys",
            },
        },
        "rng_self_test": {
            "module": "search/koubou158_stoch_rng_v1.py",
            "seed_label": rng_seed_label,
            "initial_state_term_count": len(exact_candidate_terms),
            "requested_steps": 40,
            "executed_steps": rng_walk["executed_steps"],
            "final_state_sha256": rng_walk["final_state_sha256"],
            "replay_all_steps_reproduced": rng_replay["all_steps_reproduced"],
            "replay_mismatches": rng_replay["mismatches"],
            "note": "walks the exact-cancellation candidate's term list "
                    "with the two placeholder move types (coeff_change, "
                    "translate_swap; no accept/reject rule -- see rng "
                    "module docstring), then independently re-derives the "
                    "RNG from seed_label and re-proposes every move from "
                    "scratch to verify the log is fully reproducible",
        },
        "all_self_tests_pass": all_pass,
        "grade": "candidate; placeholder score definition per work order, "
                "not falsifier-reviewed, not mathematician-designed",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_stoch_selftest_v1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU158_STOCH_EVAL_V1 self_test={'PASS' if all_pass else 'FAIL'} output={out_path.as_posix()}")
    print(f"  obstruction_support_count={obstruction_meta['aggregated_nonzero_support_count']} "
          f"(from {obstruction_meta['raw_occurrence_count']} raw occurrences)")
    print(f"  identity_score={empty_result['score']} exact_score={exact_result['score']} "
          f"partial_score={partial_result['score']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
